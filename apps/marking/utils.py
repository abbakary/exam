from io import BytesIO
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors


def generate_driver_report_pdf(dreva, results, enrollments, assignments):
    """Generate a comprehensive driver report for trainers (PDF).

    Sections:
    - Driver details and organization
    - Session enrollments
    - Assignments overview
    - Exam results table (excel-like)
    """
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=0.4*inch, bottomMargin=0.4*inch)
    story = []

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('DriverTitle', parent=styles['Heading1'], fontSize=16, alignment=1)
    h_style = ParagraphStyle('DriverHeading', parent=styles['Heading2'], fontSize=12)
    n_style = ParagraphStyle('DriverNormal', parent=styles['Normal'], fontSize=9)

    # Title
    story.append(Paragraph('DRIVER TRAINER REPORT', title_style))
    story.append(Spacer(1, 0.15*inch))

    # Driver summary
    summary_rows = [
        [Paragraph('<b>Driver Name</b>', n_style), Paragraph(dreva.full_name or '-', n_style), Paragraph('<b>Driver ID</b>', n_style), Paragraph(dreva.driver_id or '-', n_style)],
        [Paragraph('<b>Organization</b>', n_style), Paragraph(dreva.organization.name, n_style), Paragraph('<b>Status</b>', n_style), Paragraph(dreva.get_status_display(), n_style)],
        [Paragraph('<b>Email</b>', n_style), Paragraph(dreva.email or '-', n_style), Paragraph('<b>Phone</b>', n_style), Paragraph(dreva.phone or '-', n_style)],
    ]
    summary = Table(summary_rows, colWidths=[1.2*inch, 2.2*inch, 1.0*inch, 2.0*inch])
    summary.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.lightgrey),
        ('BACKGROUND', (0,0), (-1,0), colors.whitesmoke),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(summary)
    story.append(Spacer(1, 0.15*inch))

    # Sessions
    story.append(Paragraph('SESSIONS', h_style))
    session_rows = [[Paragraph('<b>Name</b>', n_style), Paragraph('<b>Period</b>', n_style), Paragraph('<b>Start</b>', n_style), Paragraph('<b>End</b>', n_style)]]
    if enrollments:
        for e in enrollments:
            s = e.training_session
            session_rows.append([Paragraph(s.name, n_style), Paragraph(s.period or '-', n_style), Paragraph(str(s.start_date), n_style), Paragraph(str(s.end_date), n_style)])
    else:
        session_rows.append([Paragraph('-', n_style)]*4)
    sessions_tbl = Table(session_rows, colWidths=[2.3*inch, 1.2*inch, 1.0*inch, 1.0*inch])
    sessions_tbl.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.lightgrey),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f1f3f5')),
    ]))
    story.append(sessions_tbl)
    story.append(Spacer(1, 0.15*inch))

    # Assignments
    story.append(Paragraph('ASSIGNMENTS', h_style))
    assign_rows = [[Paragraph('<b>Exam</b>', n_style), Paragraph('<b>Status</b>', n_style), Paragraph('<b>Due</b>', n_style)]]
    if assignments:
        for a in assignments:
            assign_rows.append([Paragraph(a.exam.title, n_style), Paragraph(a.get_status_display(), n_style), Paragraph(str(a.due_date) if a.due_date else '-', n_style)])
    else:
        assign_rows.append([Paragraph('-', n_style)]*3)
    assign_tbl = Table(assign_rows, colWidths=[3.0*inch, 1.0*inch, 1.5*inch])
    assign_tbl.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.lightgrey),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f1f3f5')),
    ]))
    story.append(assign_tbl)
    story.append(Spacer(1, 0.15*inch))

    # Results
    story.append(Paragraph('EXAM RESULTS', h_style))
    rows = [[
        Paragraph('<b>Date</b>', n_style),
        Paragraph('<b>Exam</b>', n_style),
        Paragraph('<b>Subject</b>', n_style),
        Paragraph('<b>Max</b>', n_style),
        Paragraph('<b>Obtained</b>', n_style),
        Paragraph('<b>%</b>', n_style),
        Paragraph('<b>Status</b>', n_style),
        Paragraph('<b>Marked By</b>', n_style),
    ]]
    if results:
        for r in results:
            rows.append([
                Paragraph(r.exam_date.strftime('%Y-%m-%d %H:%M') if r.exam_date else '-', n_style),
                Paragraph(r.exam.title, n_style),
                Paragraph(r.exam.subject or '-', n_style),
                Paragraph(str(r.total_marks), n_style),
                Paragraph(str(r.obtained_marks) if r.obtained_marks is not None else '-', n_style),
                Paragraph(f"{r.percentage:.2f}" if r.percentage is not None else '-', n_style),
                Paragraph(r.get_status_display(), n_style),
                Paragraph(r.marked_by or '-', n_style),
            ])
    else:
        rows.append([Paragraph('-', n_style)]*8)
    tbl = Table(rows, colWidths=[1.1*inch, 1.7*inch, 1.4*inch, 0.6*inch, 0.9*inch, 0.6*inch, 0.9*inch, 1.0*inch])
    tbl.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.lightgrey),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#e9ecef')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(tbl)

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()


def generate_marked_exam_pdf(result):
    """Generate a marked exam PDF summarizing marks and annotating questions.

    This produces a clean digital copy including:
    - Candidate (Dreva) and Exam info
    - Per-question awarded marks and optional comments
    - Overall score, percentage, status, marker and dates

    Args:
        result: ExamResult instance

    Returns:
        bytes: PDF bytes
    """
    dreva = result.dreva
    exam = result.exam

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
    story = []

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'MarkedTitle', parent=styles['Heading1'], fontSize=18, textColor=colors.HexColor('#1a1a1a'), alignment=1
    )
    heading_style = ParagraphStyle(
        'MarkedHeading', parent=styles['Heading2'], fontSize=12, textColor=colors.HexColor('#333333')
    )
    normal_style = ParagraphStyle('MarkedNormal', parent=styles['Normal'], fontSize=10)

    # Header
    story.append(Paragraph('MARKED EXAM PAPER', title_style))
    story.append(Spacer(1, 0.2 * inch))

    # Candidate/Exam info
    info_data = [
        [
            Paragraph(f"<b>Driver (Dreva) Name:</b> {dreva.full_name}", normal_style),
            Paragraph(f"<b>Driver ID:</b> {dreva.driver_id}", normal_style),
        ],
        [
            Paragraph(f"<b>Organization:</b> {dreva.organization.name}", normal_style),
            Paragraph(f"<b>Exam:</b> {exam.title}", normal_style),
        ],
        [
            Paragraph(f"<b>Subject:</b> {exam.subject}", normal_style),
            Paragraph(f"<b>Exam Date:</b> {result.exam_date.strftime('%d/%m/%Y') if result.exam_date else '-'}", normal_style),
        ],
    ]
    info_table = Table(info_data, colWidths=[3.5 * inch, 3.5 * inch])
    info_table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 0.2 * inch))

    # Summary
    total_marks = result.total_marks or exam.max_marks
    obtained = result.obtained_marks if result.obtained_marks is not None else 0
    percentage = result.percentage if result.percentage is not None else 0

    summary_data = [
        [
            Paragraph(f"<b>Total Marks:</b> {total_marks}", normal_style),
            Paragraph(f"<b>Obtained:</b> {obtained}", normal_style),
            Paragraph(f"<b>Percentage:</b> {percentage:.2f}%", normal_style),
            Paragraph(f"<b>Status:</b> {result.get_status_display()}", normal_style),
        ]
    ]
    summary_table = Table(summary_data, colWidths=[1.8 * inch, 1.8 * inch, 1.8 * inch, 1.6 * inch])
    summary_table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f8f9fa')),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(summary_table)
    story.append(Spacer(1, 0.3 * inch))

    # Per-question marks
    story.append(Paragraph('<b>QUESTION ANNOTATIONS</b>', heading_style))
    story.append(Spacer(1, 0.1 * inch))

    questions = exam.examquestion_set.all().order_by('question_number')
    responses = {r.question_id: r for r in result.responses.all()}

    rows = [[
        Paragraph('<b>No.</b>', normal_style),
        Paragraph('<b>Question</b>', normal_style),
        Paragraph('<b>Marks</b>', normal_style),
        Paragraph('<b>Comments</b>', normal_style),
    ]]

    for q in questions:
        resp = responses.get(q.id)
        awarded = resp.marks_awarded if resp and resp.marks_awarded is not None else '-'
        comments = resp.comments if resp and resp.comments else ''
        rows.append([
            Paragraph(str(q.question_number), normal_style),
            Paragraph(q.question_text, normal_style),
            Paragraph(f"{awarded}/{q.marks}", normal_style),
            Paragraph(comments, normal_style),
        ])

    table = Table(rows, colWidths=[0.6 * inch, 3.6 * inch, 1.0 * inch, 2.2 * inch])
    table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#f1f3f5')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
    ]))
    story.append(table)
    story.append(Spacer(1, 0.3 * inch))

    # Footer (marker)
    marker = result.marked_by or ''
    footer_data = [[
        Paragraph(f"<i>Marked By:</i> {marker}", normal_style),
        Paragraph(f"<i>Marked On:</i> {result.marking_date.strftime('%d/%m/%Y') if result.marking_date else datetime.now().strftime('%d/%m/%Y')}", normal_style),
    ]]
    footer = Table(footer_data, colWidths=[3.5 * inch, 3.5 * inch])
    footer.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'LEFT')]))
    story.append(footer)

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()
