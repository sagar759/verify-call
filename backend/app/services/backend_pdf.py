from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from datetime import datetime
from typing import Optional, Dict, Any
import os

def generate_claim_verification_report_from_db(
    claim_detail_data: Dict[str, Any],
    claim_data: Dict[str, Any],
    meeting_data: Optional[Dict[str, Any]] = None,
    recording_data: Optional[Dict[str, Any]] = None
) -> BytesIO:
    """Generate PDF report using claim details from DB"""

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=1*inch)

    elements = []

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=20,
        alignment=1,
        textColor=colors.darkblue
    )
    heading_style = ParagraphStyle(
        'Heading',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=12,
        textColor=colors.darkblue
    )

    # Title
    elements.append(Paragraph("VerifyCall - Claim Verification Report", title_style))
    elements.append(Spacer(1, 20))

    # Report metadata
    report_info = [
        ['Report Generated:', datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC")],
        ['Report ID:', f"RPT-{datetime.now().strftime('%Y%m%d%H%M%S')}"],
        ['Verification Status:', 'COMPLETED' if recording_data else 'PENDING']
    ]
    report_table = Table(report_info, colWidths=[2*inch, 4*inch])
    report_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    elements.append(report_table)
    elements.append(Spacer(1, 20))

    # Claim Information Section
    elements.append(Paragraph("Claim Information", heading_style))
    claim_info = [
        ['Claim Number:', claim_data.get('claim_number', 'N/A')],
        ['Patient Mobile:', claim_data.get('patient_mobile', 'N/A')],
        ['Hospital Location:', f"{claim_data.get('hospital_city', 'N/A')}, {claim_data.get('hospital_state', 'N/A')}"],
        ['Language:', claim_data.get('language', 'N/A')],
        ['Claim Status:', claim_data.get('status', 'N/A')],
        ['Created Date:', claim_data.get('created_at', 'N/A')]
    ]
    claim_table = Table(claim_info, colWidths=[2*inch, 4*inch])
    claim_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.lightblue),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    elements.append(claim_table)
    elements.append(Spacer(1, 20))

    # Claim Detail Section
    elements.append(Paragraph("Claim Details", heading_style))
    claim_detail_info = []
    for key, value in claim_detail_data.items():
        if key == 'id' or key == 'claim_number' or key == 'created_at':
            continue
        label = key.replace('_', ' ').title()
        claim_detail_info.append([f"{label}:", str(value) if value is not None else 'N/A'])
    claim_detail_table = Table(claim_detail_info, colWidths=[2*inch, 4*inch])
    claim_detail_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.lightcyan),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)
    ]))
    elements.append(claim_detail_table)
    elements.append(Spacer(1, 20))

    # Video Verification Section
    if meeting_data:
        elements.append(Paragraph("Video Verification Details", heading_style))
        meeting_info = [
            ['Session ID:', meeting_data.get('session_id', 'N/A')],
            ['Room Name:', meeting_data.get('room_name', 'N/A')],
            ['Patient Name:', meeting_data.get('patient_name', 'N/A')],
            ['Procedure:', meeting_data.get('procedure', 'N/A')],
            ['Meeting Status:', meeting_data.get('status', 'N/A')],
            ['Meeting Created:', meeting_data.get('created_at', 'N/A')]
        ]
        meeting_table = Table(meeting_info, colWidths=[2*inch, 4*inch])
        meeting_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightgreen),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(meeting_table)
        elements.append(Spacer(1, 20))

    # Recording Information Section
    if recording_data:
        elements.append(Paragraph("Recording Information", heading_style))
        recording_info = [
            ['Recording ID:', str(recording_data.get('id', 'N/A'))],
            ['S3 Key:', recording_data.get('s3_key', 'N/A')],
            ['Recording URL:', recording_data.get('s3_url', 'N/A')],
            ['Duration (seconds):', str(recording_data.get('duration_sec', 'N/A'))],
            ['File Type:', recording_data.get('mime_type', 'N/A')],
            ['Recorded At:', recording_data.get('created_at', 'N/A')]
        ]
        recording_table = Table(recording_info, colWidths=[2*inch, 4*inch])
        recording_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.lightyellow),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(recording_table)
        elements.append(Spacer(1, 20))

        # Geolocation Information
        if recording_data.get('latitude') and recording_data.get('longitude'):
            elements.append(Paragraph("Geolocation Information", heading_style))
            geo_info = [
                ['Latitude:', str(recording_data.get('latitude', 'N/A'))],
                ['Longitude:', str(recording_data.get('longitude', 'N/A'))],
                ['Accuracy (meters):', str(recording_data.get('geo_accuracy_m', 'N/A'))],
                ['Location Verified:', 'YES' if recording_data.get('latitude') else 'NO']
            ]
            geo_table = Table(geo_info, colWidths=[2*inch, 4*inch])
            geo_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.lightcoral),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            elements.append(geo_table)
            elements.append(Spacer(1, 20))

    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer
