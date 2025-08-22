from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
import os

def generate_pdf(data, qr_path="assets/qr_code.png", output_file="output/discharge_summary.pdf"):
    os.makedirs("output", exist_ok=True)
    c = canvas.Canvas(output_file, pagesize=A4)
    width, height = A4
    y = height - 50

    # Hospital Header
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(width / 2, y, "ZOOBI APPS HOSPITAL - Discharge Summary")
    y -= 25
    c.setFont("Helvetica", 10)
    c.drawCentredString(width / 2, y, f" Address: {data.get('hospital_address', 'N/A')}   |   ☎ Phone: {data.get('hospital_phone', 'N/A')}")
    y -= 25
    c.drawString(50, y, f"🗓 Date of Discharge: {data.get('discharge_date', 'N/A')}")
    c.drawRightString(width - 50, y, f" Patient ID: {data['patient_id']}")
    
    # Patient Information
    y -= 30
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, " Patient Information")
    y -= 20
    c.setFont("Helvetica", 11)
    c.drawString(50, y, f"Name: {data['name']}")
    y -= 15
    c.drawString(50, y, f"Age/Gender: {data['age']} / {data['gender']}")
    y -= 15
    c.drawString(50, y, f"Contact: {data.get('contact', 'N/A')}")
    y -= 15
    c.drawString(50, y, f"Admission Date: {data.get('admission_date', 'N/A')}")
    y -= 15
    c.drawString(50, y, f"Discharge Date: {data.get('discharge_date', 'N/A')}")

    # Reason for Admission
    y -= 25
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Reason for Admission")
    y -= 15
    c.setFont("Helvetica", 11)
    for line in data.get('reason_for_admission', '').split('\n'):
        c.drawString(70, y, line)
        y -= 15

    # Clinical Findings
    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, " Clinical Findings")
    y -= 15
    c.setFont("Helvetica", 11)
    for line in data.get('clinical_findings', '').split('\n'):
        c.drawString(70, y, line)
        y -= 15

    # Investigations Table
    investigations = data.get("investigations_table", [])
    if investigations:
        y -= 20
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y, " Investigations Done")
        y -= 20
        table_data = [["Test", "Result", "Date"]] + investigations
        table = Table(table_data, colWidths=[140, 140, 120])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold')
        ]))
        table.wrapOn(c, width, height)
        table_height = (len(investigations) + 1) * 20
        table.drawOn(c, 50, y - table_height)
        y -= table_height + 10

    # Treatment Given
    y -= 20
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, " Treatment Given")
    y -= 15
    c.setFont("Helvetica", 11)
    for line in data.get('treatment_given', '').split('\n'):
        c.drawString(70, y, line)
        y -= 15

    # Procedures
    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, " Procedures/Surgeries Performed")
    y -= 15
    c.setFont("Helvetica", 11)
    for line in data.get('procedures', '').split('\n'):
        c.drawString(70, y, line)
        y -= 15

    # Medications Table
    medications = data.get("medications_table", [])
    if medications:
        y -= 20
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y, " Medications on Discharge")
        y -= 20
        table_data = [["Medication", "Dosage", "Frequency", "Duration"]] + medications
        table = Table(table_data, colWidths=[120, 100, 100, 100])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold')
        ]))
        table.wrapOn(c, width, height)
        table_height = (len(medications) + 1) * 20
        table.drawOn(c, 50, y - table_height)
        y -= table_height + 10

    # Follow-Up Instructions
    y -= 20
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "🩺 Follow-Up Instructions")
    y -= 15
    c.setFont("Helvetica", 11)
    c.drawString(70, y, f"Next Visit: {data.get('followup_date', 'N/A')}")
    y -= 15
    c.drawString(70, y, f"Department: {data.get('followup_department', 'N/A')}")
    y -= 15
    c.drawString(70, y, f"Doctor: {data.get('followup_doctor', 'N/A')}")
    y -= 15
    c.drawString(70, y, f"Precautions: {data.get('precautions', 'N/A')}")

    # Additional Notes
    additional_notes = data.get("additional_notes", "").strip()
    if additional_notes:
        y -= 25
        c.setFont("Helvetica-Bold", 12)
        c.drawString(50, y, "ℹ️ Additional Notes")
        y -= 15
        c.setFont("Helvetica", 11)
        for line in additional_notes.split("\n"):
            c.drawString(70, y, line)
            y -= 15

    # Doctor's Details
    y -= 25
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Doctor's Details")
    y -= 15
    c.setFont("Helvetica", 11)
    c.drawString(50, y, f"Name: Dr. {data.get('doctor_name', 'N/A')}")
    y -= 15
    c.drawString(50, y, f"Department: {data.get('department', 'N/A')}")
    y -= 25
    c.drawString(50, y, "Signature: ___________________")

    # QR Code
    if os.path.exists(qr_path):
        c.drawImage(qr_path, width - 150, 50, width=100, height=100)

    # Footer
    c.setFont("Helvetica-Oblique", 9)
    c.drawCentredString(width / 2, 30, "ZOOBI APPS HOSPITAL | www.zoobiapps.com")

    c.save()
    return output_file
