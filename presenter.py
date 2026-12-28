from pathlib import Path
from datetime import datetime
import subprocess
import sys
import shutil
from tempfile import TemporaryDirectory

from pptx import Presentation
from pptx.chart.data import ChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


class ManagementPresentation:

    NAVY = RGBColor(15, 23, 42)
    SLATE = RGBColor(51, 65, 85)
    MUTED = RGBColor(100, 116, 139)
    LIGHT = RGBColor(248, 250, 252)
    WHITE = RGBColor(255, 255, 255)
    BLUE = RGBColor(37, 99, 235)
    CYAN = RGBColor(14, 165, 233)
    GREEN = RGBColor(22, 163, 74)
    BORDER = RGBColor(226, 232, 240)

    def __init__(self):
        self.presentation = Presentation()
        self.highlight_audio_file = None

        # Widescreen PowerPoint
        self.presentation.slide_width = Inches(13.333)
        self.presentation.slide_height = Inches(7.5)

    # ============================================================
    # BASIC SLIDE HELPERS
    # ============================================================

    def add_title_slide(self, title, subtitle):

        slide = self.presentation.slides.add_slide(
            self.presentation.slide_layouts[6]
        )

        self._set_background(slide, self.NAVY)
        self._add_accent_band(slide)

        self._add_text(
            slide,
            "STRATUM INTELLIGENCE",
            Inches(0.9),
            Inches(0.72),
            Inches(5),
            Inches(0.35),
            font_size=12,
            color=self.CYAN,
            bold=True,
            letter_spacing=1.5,
        )

        self._add_text(
            slide,
            title,
            Inches(0.9),
            Inches(2.15),
            Inches(10.8),
            Inches(1.1),
            font_size=38,
            color=self.WHITE,
            bold=True,
        )

        self._add_text(
            slide,
            subtitle,
            Inches(0.92),
            Inches(3.35),
            Inches(9.8),
            Inches(0.55),
            font_size=20,
            color=RGBColor(203, 213, 225),
        )

        self._add_text(
            slide,
            "Executive management review",
            Inches(0.92),
            Inches(6.58),
            Inches(4),
            Inches(0.28),
            font_size=11,
            color=RGBColor(148, 163, 184),
        )

        return slide

    def add_bullet_slide(
        self,
        title,
        bullets,
        chart_categories=None,
        chart_values=None,
        chart_title=None,
        chart_kind="column",
    ):

        slide = self.presentation.slides.add_slide(
            self.presentation.slide_layouts[6]
        )

        self._set_background(slide, self.LIGHT)
        self._add_slide_header(slide, title)

        has_chart = chart_categories and chart_values
        body_width = 5.1 if has_chart else 11.3

        body = slide.shapes.add_textbox(
            Inches(0.78),
            Inches(1.55),
            Inches(body_width),
            Inches(4.9),
        )
        frame = body.text_frame
        frame.clear()
        frame.word_wrap = True
        frame.margin_left = Inches(0.15)
        frame.margin_right = Inches(0.15)
        frame.margin_top = Inches(0.08)
        frame.margin_bottom = Inches(0)

        for index, bullet in enumerate(bullets):
            paragraph = (
                frame.paragraphs[0]
                if index == 0
                else frame.add_paragraph()
            )
            paragraph.text = f"•  {bullet}"
            paragraph.font.size = Pt(16)
            paragraph.font.color.rgb = self.SLATE
            paragraph.space_after = Pt(16)
            paragraph.line_spacing = 1.12

        if has_chart:
            self._add_chart(
                slide,
                chart_categories,
                chart_values,
                chart_title or title,
                chart_kind,
            )

        self._add_slide_footer(slide)

        return slide

    def add_metric_slide(
        self,
        title,
        metrics,
    ):
        """
        Create a management KPI slide.

        metrics example:

        [
            ("Revenue", "$2.4M"),
            ("Profit", "$900K"),
            ("Margin", "37.5%"),
            ("Clients", "8"),
        ]
        """

        slide = self.presentation.slides.add_slide(
            self.presentation.slide_layouts[6]
        )
        self._set_background(slide, self.LIGHT)
        self._add_slide_header(slide, title)

        start_x = 0.8
        box_width = 2.82
        gap = 0.32

        for index, (label, value) in enumerate(metrics):

            x = start_x + index * (box_width + gap)

            card = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE,
                Inches(x),
                Inches(2.05),
                Inches(box_width),
                Inches(2.35),
            )
            card.fill.solid()
            card.fill.fore_color.rgb = self.WHITE
            card.line.color.rgb = self.BORDER

            accent = slide.shapes.add_shape(
                MSO_SHAPE.RECTANGLE,
                Inches(x + 0.22),
                Inches(2.28),
                Inches(0.08),
                Inches(0.42),
            )
            accent.fill.solid()
            accent.fill.fore_color.rgb = (
                self.BLUE if index % 2 == 0 else self.CYAN
            )
            accent.line.fill.background()

            self._add_text(
                slide,
                label.upper(),
                Inches(x + 0.42),
                Inches(2.26),
                Inches(box_width - 0.65),
                Inches(0.42),
                font_size=11,
                color=self.MUTED,
                bold=True,
            )
            self._add_text(
                slide,
                str(value),
                Inches(x + 0.42),
                Inches(3.02),
                Inches(box_width - 0.65),
                Inches(0.75),
                font_size=27,
                color=self.NAVY,
                bold=True,
            )

        self._add_text(
            slide,
            "Management snapshot",
            Inches(0.82),
            Inches(5.35),
            Inches(5),
            Inches(0.35),
            font_size=12,
            color=self.MUTED,
            bold=True,
        )
        self._add_slide_footer(slide)

        return slide

    def _set_background(self, slide, color):
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = color

    def _add_accent_band(self, slide):
        band = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(12.72),
            Inches(0),
            Inches(0.61),
            Inches(7.5),
        )
        band.fill.solid()
        band.fill.fore_color.rgb = self.BLUE
        band.line.fill.background()

        detail = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(12.72),
            Inches(0),
            Inches(0.61),
            Inches(1.15),
        )
        detail.fill.solid()
        detail.fill.fore_color.rgb = self.CYAN
        detail.line.fill.background()

    def _add_slide_header(self, slide, title):
        accent = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0),
            Inches(0),
            Inches(0.16),
            Inches(7.5),
        )
        accent.fill.solid()
        accent.fill.fore_color.rgb = self.BLUE
        accent.line.fill.background()

        self._add_text(
            slide,
            "STRATUM INTELLIGENCE",
            Inches(0.78),
            Inches(0.38),
            Inches(4),
            Inches(0.25),
            font_size=10,
            color=self.BLUE,
            bold=True,
        )
        self._add_text(
            slide,
            title,
            Inches(0.78),
            Inches(0.72),
            Inches(11.7),
            Inches(0.55),
            font_size=27,
            color=self.NAVY,
            bold=True,
        )

    def _add_slide_footer(self, slide):
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0.78),
            Inches(6.95),
            Inches(11.75),
            Inches(0.015),
        )
        line.fill.solid()
        line.fill.fore_color.rgb = self.BORDER
        line.line.fill.background()

        self._add_text(
            slide,
            "CONFIDENTIAL • MANAGEMENT USE",
            Inches(0.78),
            Inches(7.05),
            Inches(5),
            Inches(0.2),
            font_size=8,
            color=self.MUTED,
            bold=True,
        )

    def _add_text(
        self,
        slide,
        text,
        left,
        top,
        width,
        height,
        font_size=16,
        color=None,
        bold=False,
        letter_spacing=None,
        align=PP_ALIGN.LEFT,
    ):
        box = slide.shapes.add_textbox(
            left,
            top,
            width,
            height,
        )
        frame = box.text_frame
        frame.clear()
        frame.word_wrap = True
        frame.margin_left = 0
        frame.margin_right = 0
        frame.margin_top = 0
        frame.margin_bottom = 0
        frame.vertical_anchor = MSO_ANCHOR.MIDDLE

        paragraph = frame.paragraphs[0]
        paragraph.text = text
        paragraph.alignment = align
        paragraph.font.size = Pt(font_size)
        paragraph.font.bold = bold
        paragraph.font.color.rgb = color or self.NAVY

        if letter_spacing is not None:
            paragraph.font._element.set(
                "spc",
                str(letter_spacing * 100),
            )

        return box

    def _add_chart(
        self,
        slide,
        categories,
        values,
        title,
        kind,
    ):
        panel = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(6.25),
            Inches(1.48),
            Inches(6.28),
            Inches(5.18),
        )
        panel.fill.solid()
        panel.fill.fore_color.rgb = self.WHITE
        panel.line.color.rgb = self.BORDER

        self._add_text(
            slide,
            title,
            Inches(6.62),
            Inches(1.78),
            Inches(5.55),
            Inches(0.38),
            font_size=13,
            color=self.SLATE,
            bold=True,
        )

        chart_data = ChartData()
        chart_data.categories = categories
        chart_data.add_series("Value", values)

        chart_type = (
            XL_CHART_TYPE.LINE_MARKERS
            if kind == "line"
            else XL_CHART_TYPE.BAR_CLUSTERED
            if kind == "bar"
            else XL_CHART_TYPE.COLUMN_CLUSTERED
        )

        chart_frame = slide.shapes.add_chart(
            chart_type,
            Inches(6.58),
            Inches(2.18),
            Inches(5.55),
            Inches(3.95),
            chart_data,
        )
        chart = chart_frame.chart
        chart.has_title = False
        chart.has_legend = False
        chart.chart_style = 10
        chart.category_axis.tick_labels.font.size = Pt(10)
        chart.category_axis.tick_labels.font.color.rgb = self.MUTED
        chart.value_axis.tick_labels.font.size = Pt(10)
        chart.value_axis.tick_labels.font.color.rgb = self.MUTED
        chart.value_axis.has_major_gridlines = True
        chart.value_axis.major_gridlines.format.line.color.rgb = self.BORDER

        series = chart.series[0]
        series.format.fill.solid()
        series.format.fill.fore_color.rgb = self.BLUE
        series.format.line.color.rgb = self.BLUE

    # ============================================================
    # REAL MANAGEMENT PRESENTATION
    # ============================================================

    def generate_management_presentation(
        self,
        financial,
        revenue_year,
        services,
        clients,
        teams,
        employees,
        projects,
        insights,
        presentation_type="Executive Annual Review",
        include_voice_highlights=True,
    ):
        """
        Generate a management presentation using
        actual company analytics.
        """

        # --------------------------------------------------------
        # SLIDE 1
        # --------------------------------------------------------

        self.add_title_slide(
            "Stratum Intelligence",
            presentation_type,
        )

        # --------------------------------------------------------
        # SLIDE 2 — EXECUTIVE OVERVIEW
        # --------------------------------------------------------

        revenue = financial.get("revenue", 0)
        profit = financial.get("profit", 0)
        margin = financial.get("margin", 0)

        self.add_metric_slide(
            "Executive Overview",
            [
                ("Revenue", self.money(revenue)),
                ("Profit", self.money(profit)),
                ("Margin", f"{margin:.1f}%"),
                ("Clients", str(len(clients))),
            ],
        )

        # --------------------------------------------------------
        # SLIDE 3 — REVENUE
        # --------------------------------------------------------

        revenue_bullets = []

        if not revenue_year.empty:

            latest = revenue_year.iloc[-1]

            revenue_bullets.append(
                f"Latest reported revenue: "
                f"{self.money(latest['revenue'])}."
            )

            if "yoy_growth" in revenue_year.columns:

                growth = latest["yoy_growth"]

                if growth == growth:

                    revenue_bullets.append(
                        f"Year-over-year revenue growth: "
                        f"{growth:.1f}%."
                    )

        revenue_bullets.append(
            f"Total company revenue across available data: "
            f"{self.money(revenue)}."
        )

        revenue_bullets.append(
            f"Total company profit: "
            f"{self.money(profit)}."
        )

        chart_categories = None
        chart_values = None

        if not revenue_year.empty:
            chart_categories = [
                str(value)
                for value in revenue_year["year"].tolist()
            ]
            chart_values = [
                float(value)
                for value in revenue_year["revenue"].tolist()
            ]

        self.add_bullet_slide(
            "Revenue & Financial Performance",
            revenue_bullets,
            chart_categories=chart_categories,
            chart_values=chart_values,
            chart_title="Revenue trend",
            chart_kind="line",
        )

        # --------------------------------------------------------
        # SLIDE 4 — SERVICE PERFORMANCE
        # --------------------------------------------------------

        service_bullets = []

        if not services.empty:

            top_service = services.iloc[0]

            service_bullets.append(
                f"{top_service['service_name']} is the "
                f"most profitable service."
            )

            service_bullets.append(
                f"It generated approximately "
                f"{self.money(top_service['profit'])} "
                f"in profit."
            )

            service_bullets.append(
                f"Its profit margin is "
                f"{top_service['profit_margin']:.1f}%."
            )

            if len(services) > 1:

                second = services.iloc[1]

                service_bullets.append(
                    f"The next strongest service is "
                    f"{second['service_name']}."
                )

        else:

            service_bullets.append(
                "No service profitability data is available."
            )

        chart_categories = None
        chart_values = None

        if not services.empty:
            top_services = services.head(5)
            chart_categories = (
                top_services["service_name"].astype(str).tolist()
            )
            chart_values = [
                float(value)
                for value in top_services["profit"].tolist()
            ]

        self.add_bullet_slide(
            "Service Performance",
            service_bullets,
            chart_categories=chart_categories,
            chart_values=chart_values,
            chart_title="Profit by service",
            chart_kind="bar",
        )

        # --------------------------------------------------------
        # SLIDE 5 — CLIENT PERFORMANCE
        # --------------------------------------------------------

        client_bullets = []

        if not clients.empty:

            top_client = clients.iloc[0]

            client_bullets.append(
                f"{top_client['client_name']} is the "
                f"largest client by revenue."
            )

            client_bullets.append(
                f"Client revenue contribution is approximately "
                f"{self.money(top_client['revenue'])}."
            )

            client_bullets.append(
                f"The client portfolio contains "
                f"{len(clients)} clients with project revenue."
            )

        else:

            client_bullets.append(
                "No client performance data is available."
            )

        chart_categories = None
        chart_values = None

        if not clients.empty:
            top_clients = clients.head(5)
            chart_categories = (
                top_clients["client_name"].astype(str).tolist()
            )
            chart_values = [
                float(value)
                for value in top_clients["revenue"].tolist()
            ]

        self.add_bullet_slide(
            "Client Performance",
            client_bullets,
            chart_categories=chart_categories,
            chart_values=chart_values,
            chart_title="Revenue by client",
            chart_kind="bar",
        )

        # --------------------------------------------------------
        # SLIDE 6 — WORKFORCE
        # --------------------------------------------------------

        workforce_bullets = []

        workforce_bullets.append(
            f"Stratum currently has "
            f"{len(employees)} employees in the available dataset."
        )

        if not teams.empty:

            best_team = teams.iloc[0]

            workforce_bullets.append(
                f"{best_team['team']} has the highest average "
                f"employee performance score at "
                f"{best_team['average_performance']:.1f}."
            )

        if "performance_score" in employees.columns:

            average_performance = (
                employees["performance_score"]
                .mean()
            )

            workforce_bullets.append(
                f"Overall average employee performance "
                f"is {average_performance:.1f}."
            )

        chart_categories = None
        chart_values = None

        if not teams.empty:
            chart_categories = (
                teams["team"].astype(str).tolist()
            )
            chart_values = [
                float(value)
                for value in teams["average_performance"].tolist()
            ]

        self.add_bullet_slide(
            "Workforce Performance",
            workforce_bullets,
            chart_categories=chart_categories,
            chart_values=chart_values,
            chart_title="Average performance by team",
            chart_kind="bar",
        )

        # --------------------------------------------------------
        # SLIDE 7 — PROJECT PORTFOLIO
        # --------------------------------------------------------

        project_bullets = []

        project_bullets.append(
            f"The portfolio contains "
            f"{len(projects)} projects."
        )

        if "status" in projects.columns:

            active = projects[
                projects["status"]
                .astype(str)
                .str.lower()
                .eq("in progress")
            ]

            completed = projects[
                projects["status"]
                .astype(str)
                .str.lower()
                .eq("completed")
            ]

            project_bullets.append(
                f"{len(active)} projects are currently "
                f"in progress."
            )

            project_bullets.append(
                f"{len(completed)} projects are marked completed."
            )

        if "revenue" in projects.columns:

            project_bullets.append(
                f"Total project revenue is approximately "
                f"{self.money(projects['revenue'].sum())}."
            )

        chart_categories = None
        chart_values = None

        if "status" in projects.columns:
            status_counts = (
                projects["status"]
                .astype(str)
                .value_counts()
            )
            chart_categories = status_counts.index.tolist()
            chart_values = [
                float(value)
                for value in status_counts.values.tolist()
            ]

        self.add_bullet_slide(
            "Project Portfolio",
            project_bullets,
            chart_categories=chart_categories,
            chart_values=chart_values,
            chart_title="Project status",
            chart_kind="column",
        )

        # --------------------------------------------------------
        # SLIDE 8 — MANAGEMENT INSIGHTS
        # --------------------------------------------------------

        insight_bullets = []

        for insight in insights[:6]:

            cleaned = (
                str(insight)
                .replace("**", "")
            )

            insight_bullets.append(
                cleaned
            )

        if not insight_bullets:

            insight_bullets.append(
                "No management insights are currently available."
            )

        self.add_bullet_slide(
            "Management Insights",
            insight_bullets,
        )

        # --------------------------------------------------------
        # SLIDE 9 — RECOMMENDATIONS
        # --------------------------------------------------------

        recommendations = []

        if not services.empty:

            recommendations.append(
                f"Evaluate opportunities to expand "
                f"{services.iloc[0]['service_name']} capacity."
            )

        if not clients.empty:

            recommendations.append(
                f"Develop expansion opportunities across "
                f"the existing client portfolio."
            )

        if not employees.empty:

            recommendations.append(
                "Review workforce allocation and available "
                "capacity across teams."
            )

        recommendations.append(
            "Continue monitoring profitability and project "
            "performance at management level."
        )

        self.add_bullet_slide(
            "Management Recommendations",
            recommendations,
        )

        # --------------------------------------------------------
        # SLIDE 10 — CLOSING
        # --------------------------------------------------------

        self.add_title_slide(
            "Stratum Intelligence",
            "Executive Management Review — End",
        )

        # --------------------------------------------------------
        # PRESENTATION-LEVEL AI VOICE HIGHLIGHTS
        # --------------------------------------------------------

        if include_voice_highlights:
            self._add_highlight_narration(
                financial,
                revenue_year,
                services,
                clients,
                teams,
                projects,
                insights,
            )

        # --------------------------------------------------------
        # SAVE
        # --------------------------------------------------------

        output_directory = Path(
            "generated_reports"
        )

        output_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        output_file = (
            output_directory
            / f"stratum_management_{timestamp}.pptx"
        )

        self.presentation.save(
            output_file
        )

        return output_file

    def _add_highlight_narration(
        self,
        financial,
        revenue_year,
        services,
        clients,
        teams,
        projects,
        insights,
    ):
        """Create one concise narration covering the presentation highlights."""

        try:
            import pyttsx3
        except ImportError as error:
            raise RuntimeError(
                "Speech synthesis requires the 'pyttsx3' package."
            ) from error

        highlights = ["Stratum management presentation highlights."]

        revenue = financial.get("revenue", 0)
        profit = financial.get("profit", 0)
        margin = financial.get("margin", 0)
        highlights.append(
            f"Revenue is {self.money(revenue)}, "
            f"profit is {self.money(profit)}, "
            f"and the profit margin is {margin:.1f} percent."
        )

        if not revenue_year.empty:
            latest = revenue_year.iloc[-1]
            highlights.append(
                f"Latest reported revenue is "
                f"{self.money(latest['revenue'])}."
            )

        if not services.empty:
            top_service = services.iloc[0]
            highlights.append(
                f"{top_service['service_name']} is the strongest "
                f"service by profit."
            )

        if not clients.empty:
            top_client = clients.iloc[0]
            highlights.append(
                f"{top_client['client_name']} is the largest client "
                "by revenue."
            )

        if not teams.empty:
            best_team = teams.iloc[0]
            highlights.append(
                f"{best_team['team']} has the highest average "
                "employee performance score."
            )

        if not projects.empty:
            active = projects[
                projects["status"].astype(str).str.lower().eq("in progress")
            ] if "status" in projects.columns else projects.iloc[0:0]
            highlights.append(
                f"The portfolio contains {len(projects)} projects, "
                f"including {len(active)} currently in progress."
            )

        if insights:
            highlights.append(
                str(insights[0]).replace("**", "")
            )

        script = " ".join(highlights)

        output_directory = Path("generated_reports")
        output_directory.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        audio_file = (
            output_directory
            / f"stratum_highlights_{timestamp}.wav"
        )

        with TemporaryDirectory() as temporary_directory:
            temporary_audio = Path(temporary_directory) / "highlights.wav"
            synthesis_code = (
                "import sys, pyttsx3;"
                "engine = pyttsx3.init();"
                "engine.save_to_file(sys.argv[1], sys.argv[2]);"
                "engine.runAndWait()"
            )
            result = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    synthesis_code,
                    script,
                    str(temporary_audio),
                ],
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
            )

            if result.returncode != 0:
                raise RuntimeError(
                    "AI voice highlight synthesis failed: "
                    f"{result.stderr.strip()}"
                )

            audio_file.write_bytes(temporary_audio.read_bytes())

        self.highlight_audio_file = audio_file

    def generate_voice_presentation(
        self,
        financial,
        revenue_year,
        services,
        clients,
        teams,
        employees,
        projects,
        insights,
        presentation_type="Executive Annual Review",
        include_financials=True,
        include_services=True,
        include_clients=True,
        include_workforce=True,
        include_recommendations=True,
    ):
        """Generate a polished executive voice brief without a PowerPoint."""

        revenue = financial.get("revenue", 0)
        profit = financial.get("profit", 0)
        margin = financial.get("margin", 0)

        opening = (
            f"Good day. This is your Stratum {presentation_type}. "
            "I will provide a concise executive briefing based on the "
            "latest available business data."
        )

        sections = []

        if include_financials:
            sections.append(
                f"Executive financial overview. "
                f"Revenue is {self.money(revenue)}, "
                f"profit is {self.money(profit)}, "
                f"and the profit margin is {margin:.1f} percent."
            )

            if not revenue_year.empty:
                latest = revenue_year.iloc[-1]
                sections.append(
                    f"The latest reported revenue is "
                    f"{self.money(latest['revenue'])}."
                )

        if include_services and not services.empty:
            top_service = services.iloc[0]
            sections.append(
                f"Service performance. "
                f"{top_service['service_name']} is the strongest service "
                f"by profit, with approximately "
                f"{self.money(top_service['profit'])} in profit "
                f"and a {top_service['profit_margin']:.1f} percent margin."
            )

        if include_clients and not clients.empty:
            top_client = clients.iloc[0]
            sections.append(
                f"Client performance. "
                f"{top_client['client_name']} is the largest client by "
                f"revenue, contributing approximately "
                f"{self.money(top_client['revenue'])}."
            )

        if include_workforce:
            sections.append(
                f"Workforce overview. "
                f"The available dataset includes {len(employees)} employees."
            )

            if not teams.empty:
                best_team = teams.iloc[0]
                sections.append(
                    f"{best_team['team']} has the highest average "
                    f"employee performance score at "
                    f"{best_team['average_performance']:.1f}."
                )

        if not projects.empty:
            active = projects[
                projects["status"].astype(str).str.lower().eq("in progress")
            ] if "status" in projects.columns else projects.iloc[0:0]
            sections.append(
                f"Project portfolio. "
                f"There are {len(projects)} projects, "
                f"including {len(active)} currently in progress."
            )

        if insights:
            sections.append(
                "Management insight. "
                + str(insights[0]).replace("**", "")
            )

        if include_recommendations:
            recommendations = []

            if include_services and not services.empty:
                recommendations.append(
                    f"expand {services.iloc[0]['service_name']} capacity"
                )

            if include_clients and not clients.empty:
                recommendations.append(
                    "develop the existing client portfolio"
                )

            if include_workforce and not employees.empty:
                recommendations.append(
                    "review workforce allocation and capacity"
                )

            if recommendations:
                sections.append(
                    "Management priorities. "
                    + ", ".join(recommendations)
                    + "."
                )

        closing = (
            "Key details to remember. "
            f"Revenue {self.money(revenue)}. "
            f"Profit {self.money(profit)}. "
            f"Margin {margin:.1f} percent. "
        )

        if include_services and not services.empty:
            closing += (
                f"Leading service "
                f"{services.iloc[0]['service_name']}. "
            )

        if include_clients and not clients.empty:
            closing += (
                f"Largest client "
                f"{clients.iloc[0]['client_name']}. "
            )

        closing += "That concludes this executive briefing."

        output_directory = Path("generated_reports")
        output_directory.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        audio_file = (
            output_directory
            / f"stratum_executive_voice_{timestamp}.wav"
        )

        with TemporaryDirectory() as temporary_directory:
            temporary_audio = Path(temporary_directory) / "voice.wav"
            voice_script = (
                opening
                + " "
                + " ".join(sections)
                + " "
                + closing
            )
            espeak_ng = shutil.which("espeak-ng")

            if espeak_ng:
                result = subprocess.run(
                    [
                        espeak_ng,
                        "-w",
                        str(temporary_audio),
                        "-s",
                        "145",
                        "-v",
                        "en-us",
                        voice_script,
                    ],
                    capture_output=True,
                    text=True,
                    timeout=90,
                    check=False,
                )
            else:
                try:
                    import pyttsx3
                except ImportError as error:
                    raise RuntimeError(
                        "Speech synthesis requires the 'pyttsx3' package."
                    ) from error

                synthesis_code = (
                    "import sys, pyttsx3;"
                    "engine = pyttsx3.init();"
                    "voices = engine.getProperty('voices');"
                    "voice = next((v for v in voices if 'Hazel' in v.name), voices[0]);"
                    "engine.setProperty('voice', voice.id);"
                    "engine.setProperty('volume', 0.90);"
                    "engine.setProperty('rate', 145);"
                    "engine.save_to_file(sys.argv[1], sys.argv[2]);"
                    "engine.runAndWait()"
                )
                result = subprocess.run(
                    [
                        sys.executable,
                        "-c",
                        synthesis_code,
                        voice_script,
                        str(temporary_audio),
                    ],
                    capture_output=True,
                    text=True,
                    timeout=90,
                    check=False,
                )

            if result.returncode != 0:
                raise RuntimeError(
                    "Executive voice synthesis failed: "
                    f"{result.stderr.strip()}"
                )

            audio_file.write_bytes(temporary_audio.read_bytes())

        self.highlight_audio_file = audio_file
        return audio_file

    # ============================================================
    # FORMATTING
    # ============================================================

    @staticmethod
    def money(value):

        if value is None:
            return "$0"

        try:
            value = float(value)
        except (TypeError, ValueError):
            return "$0"

        if abs(value) >= 1_000_000:
            return f"${value / 1_000_000:.1f}M"

        if abs(value) >= 1_000:
            return f"${value / 1_000:.0f}K"

        return f"${value:,.0f}"