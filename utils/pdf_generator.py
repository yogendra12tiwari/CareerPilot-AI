from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(
    filename,
    score,
    career_score,
    predicted_role,
    confidence,
    skills,
    missing_skills,
    roadmap,
):

    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(filename)

    story = []

    story.append(
        Paragraph("<b>CareerPilot AI Report</b>", styles["Title"])
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(f"Resume Score : {score}/100", styles["Normal"])
    )

    story.append(
        Paragraph(
            f"Career Readiness : {career_score}%",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Predicted Role : {predicted_role}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"Confidence : {confidence*100:.2f}%",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph("<b>Detected Skills</b>", styles["Heading2"])
    )

    for skill in skills:
        story.append(
            Paragraph(f"• {skill}", styles["Normal"])
        )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph("<b>Missing Skills</b>", styles["Heading2"])
    )

    for skill in missing_skills:
        story.append(
            Paragraph(f"• {skill}", styles["Normal"])
        )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph("<b>Learning Roadmap</b>", styles["Heading2"])
    )

    for week, topic in enumerate(roadmap, start=1):

        story.append(
            Paragraph(
                f"Week {week}: {topic}",
                styles["Normal"]
            )
        )

    doc.build(story)