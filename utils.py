from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from datetime import datetime


def generate_pdf(
    patient_name,
    age,
    gender,
    height,
    weight,
    bp_high,
    bp_low,
    cholesterol,
    glucose,
    smoking,
    alcohol,
    activity,
    prediction,
    probability
):

    file_name = "Heart_Disease_Report.pdf"

    doc = SimpleDocTemplate(file_name)

    styles = getSampleStyleSheet()

    story = []

    # Title
    title = Paragraph(
        "<b><font size=20 color='red'>Heart Disease Prediction Report</font></b>",
        styles["Title"]
    )

    story.append(title)

    story.append(Spacer(1,20))

    # Date
    today = datetime.now().strftime("%d-%m-%Y %H:%M")

    story.append(
        Paragraph(f"<b>Date:</b> {today}", styles["Normal"])
    )

    story.append(Spacer(1,15))

    # Table
    data = [

        ["Patient Name", patient_name],

        ["Age", age],

        ["Gender", gender],

        ["Height", f"{height} cm"],

        ["Weight", f"{weight} kg"],

        ["Blood Pressure", f"{bp_high}/{bp_low}"],

        ["Cholesterol", cholesterol],

        ["Glucose", glucose],

        ["Smoking", smoking],

        ["Alcohol", alcohol],

        ["Physical Activity", activity],

        ["Prediction", prediction],

        ["Risk Probability", f"{probability:.2f}%"]

    ]

    table = Table(data, colWidths=[180,250])

    table.setStyle(TableStyle([

        ("BACKGROUND",(0,0),(-1,0),colors.red),

        ("TEXTCOLOR",(0,0),(-1,0),colors.white),

        ("GRID",(0,0),(-1,-1),1,colors.black),

        ("BACKGROUND",(0,1),(0,-1),colors.lightgrey),

        ("FONTNAME",(0,0),(-1,-1),"Helvetica"),

        ("BOTTOMPADDING",(0,0),(-1,0),12),

    ]))

    story.append(table)

    story.append(Spacer(1,25))

    # Recommendation

    story.append(
        Paragraph("<b>Recommendations</b>",styles["Heading2"])
    )

    if prediction=="Heart Disease Detected":

        recommendations = """

        • Consult a Cardiologist immediately.<br/><br/>

        • Exercise at least 30 minutes daily.<br/><br/>

        • Reduce salt and sugar intake.<br/><br/>

        • Avoid smoking and alcohol.<br/><br/>

        • Monitor blood pressure regularly.<br/><br/>

        """

    else:

        recommendations = """

        • Continue regular exercise.<br/><br/>

        • Eat a balanced diet.<br/><br/>

        • Drink plenty of water.<br/><br/>

        • Maintain healthy body weight.<br/><br/>

        • Get annual health checkups.<br/><br/>

        """

    story.append(
        Paragraph(recommendations,styles["Normal"])
    )

    story.append(Spacer(1,30))

    story.append(
        Paragraph(
            "<b>Developed by:</b> Sushmita Jetta",
            styles["Normal"]
        )
    )

    doc.build(story)

    return file_name