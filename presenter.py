from pathlib import Path
from datetime import datetime

from pptx import Presentation
from pptx.util import Inches, Pt


class ManagementPresentation:

    def __init__(self):
        self.presentation = Presentation()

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

        title_box = slide.shapes.add_textbox(
            Inches(1),
            Inches(2.1),
            Inches(11),
            Inches(1),
        )

        title_text = title_box.text_frame.paragraphs[0]
        title_text.text = title
        title_text.font.size = Pt(34)
        title_text.font.bold = True

        subtitle_box = slide.shapes.add_textbox(
            Inches(1),
            Inches(3.4),
            Inches(11),
            Inches(1),
        )

        subtitle_text = subtitle_box.text_frame.paragraphs[0]
        subtitle_text.text = subtitle
        subtitle_text.font.size = Pt(20)

        return slide

    def add_bullet_slide(self, title, bullets):

        slide = self.presentation.slides.add_slide(
            self.presentation.slide_layouts[6]
        )

        title_box = slide.shapes.add_textbox(
            Inches(0.8),
            Inches(0.5),
            Inches(11.5),
            Inches(0.8),
        )

        title_text = title_box.text_frame.paragraphs[0]
        title_text.text = title
        title_text.font.size = Pt(28)
        title_text.font.bold = True

        body_box = slide.shapes.add_textbox(
            Inches(1),
            Inches(1.5),
            Inches(11),
            Inches(5),
        )

        body = body_box.text_frame
        body.clear()

        for index, bullet in enumerate(bullets):

            if index == 0:
                paragraph = body.paragraphs[0]
            else:
                paragraph = body.add_paragraph()

            paragraph.text = bullet
            paragraph.font.size = Pt(20)
            paragraph.space_after = Pt(14)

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

        title_box = slide.shapes.add_textbox(
            Inches(0.8),
            Inches(0.5),
            Inches(11.5),
            Inches(0.8),
        )

        title_text = title_box.text_frame.paragraphs[0]
        title_text.text = title
        title_text.font.size = Pt(28)
        title_text.font.bold = True

        start_x = 0.8
        box_width = 2.8
        gap = 0.25

        for index, (label, value) in enumerate(metrics):

            x = start_x + index * (box_width + gap)

            box = slide.shapes.add_textbox(
                Inches(x),
                Inches(2),
                Inches(box_width),
                Inches(2.2),
            )

            frame = box.text_frame
            frame.clear()

            paragraph = frame.paragraphs[0]
            paragraph.text = label
            paragraph.font.size = Pt(16)
            paragraph.font.bold = True

            value_paragraph = frame.add_paragraph()
            value_paragraph.text = str(value)
            value_paragraph.font.size = Pt(30)
            value_paragraph.font.bold = True

        return slide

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

        self.add_bullet_slide(
            "Revenue & Financial Performance",
            revenue_bullets,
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

        self.add_bullet_slide(
            "Service Performance",
            service_bullets,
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

        self.add_bullet_slide(
            "Client Performance",
            client_bullets,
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

        self.add_bullet_slide(
            "Workforce Performance",
            workforce_bullets,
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

        self.add_bullet_slide(
            "Project Portfolio",
            project_bullets,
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
            return f
            "${value / 1_000:.0f}K"

        return f"${value:,.0f}"