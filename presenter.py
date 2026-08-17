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

    def add_title_slide(self, title, subtitle):

        slide = self.presentation.slides.add_slide(
            self.presentation.slide_layouts[6]
        )

        title_box = slide.shapes.add_textbox(
            Inches(1),
            Inches(2.2),
            Inches(11),
            Inches(1),
        )

        title_text = title_box.text_frame.paragraphs[0]
        title_text.text = title
        title_text.font.size = Pt(34)
        title_text.font.bold = True

        subtitle_box = slide.shapes.add_textbox(
            Inches(1),
            Inches(3.5),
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
            Inches(1.6),
            Inches(11),
            Inches(4.8),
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

    def generate_test_presentation(self):

        # Slide 1
        self.add_title_slide(
            "Stratum Intelligence",
            "Annual Business Performance Review",
        )

        # Slide 2
        self.add_bullet_slide(
            "Executive Summary",
            [
                "Revenue performance will be analyzed from company data.",
                "Team performance will be included.",
                "Service performance will be included.",
                "Client performance will be included.",
                "AI-generated recommendations will be added later.",
            ],
        )

        # Create output directory
        output_directory = Path("generated_reports")
        output_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        # Create unique filename
        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        output_file = (
            output_directory
            / f"stratum_test_{timestamp}.pptx"
        )

        # Save PowerPoint
        self.presentation.save(output_file)

        return output_file