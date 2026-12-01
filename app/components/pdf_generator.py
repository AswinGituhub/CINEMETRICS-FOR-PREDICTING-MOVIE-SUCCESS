import io
import datetime
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors


def generate_prediction_pdf(inputs: dict, results: dict) -> bytes:
    """
    Generate a professional executive PDF report for a movie prediction result using ReportLab.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    
    story = []
    styles = getSampleStyleSheet()
    
    # Custom Styles
    brand_style = ParagraphStyle(
        'BrandHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12,
        textColor=colors.HexColor('#6366f1'),
        spaceAfter=4
    )
    
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=colors.HexColor('#0f172a'),
        spaceAfter=4
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=14
    )
    
    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#1e293b'),
        spaceBefore=12,
        spaceAfter=8
    )
    
    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor('#334155')
    )
    
    bold_body_style = ParagraphStyle(
        'BoldBodyTextCustom',
        parent=body_style,
        fontName='Helvetica-Bold',
        textColor=colors.HexColor('#0f172a')
    )
    
    is_success = results.get('is_successful', False)
    verdict_color = colors.HexColor('#059669') if is_success else colors.HexColor('#dc2626')
    
    verdict_title_style = ParagraphStyle(
        'VerdictTitle',
        parent=body_style,
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=verdict_color
    )
    
    # Document Header with Brand Banner
    movie_title = inputs.get('movie_title', 'Film Project Forecast')
    story.append(Paragraph("CINEMETRICS PREDICTIVE INTELLIGENCE & FORECASTING SYSTEM", brand_style))
    story.append(Paragraph(f"Commercial Viability Analysis: {movie_title}", title_style))
    
    today_str = datetime.date.today().strftime('%B %d, %Y')
    report_id = f"CIN-{datetime.date.today().strftime('%Y%m%d')}-{abs(hash(movie_title)) % 10000:04d}"
    story.append(Paragraph(f"Report ID: <b>{report_id}</b> &nbsp;|&nbsp; Generated on <b>{today_str}</b> &nbsp;|&nbsp; Benchmark Target: <b>ROI &ge; 2.0x</b>", subtitle_style))
    story.append(Spacer(1, 4))
    
    # Section 1: Executive Verdict & Viability Summary Box
    verdict_label = "GREENLIGHT: COMMERCIALLY VIABLE" if is_success else "CAUTION: COMMERCIAL RISK DETECTED"
    bg_verdict = colors.HexColor('#f0fdf4') if is_success else colors.HexColor('#fef2f2')
    border_verdict = colors.HexColor('#86efac') if is_success else colors.HexColor('#fca5a5')
    
    budget_val = inputs.get('budget', 35000000)
    target_rev = budget_val * 2.0
    
    verdict_box_data = [
        [
            Paragraph(f"Executive Decision: <b>{verdict_label}</b>", verdict_title_style),
            Paragraph(f"Confidence Level<br/><b>{results.get('confidence_level', 'Moderate')}</b>", bold_body_style)
        ],
        [
            Paragraph(
                f"The pre-release inference engine estimates a <b>{results.get('success_probability')}%</b> probability of theatrical commercial viability (achieving worldwide gross of at least <b>${target_rev:,.0f}</b> on a <b>${budget_val:,.0f}</b> budget).", 
                body_style
            ),
            Paragraph(
                f"Success Prob: <b>{results.get('success_probability')}%</b><br/>"
                f"Risk Prob: <b>{results.get('unsuccessful_probability')}%</b>", 
                body_style
            )
        ]
    ]
    
    verdict_table = Table(verdict_box_data, colWidths=[380, 160])
    verdict_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg_verdict),
        ('BOX', (0,0), (-1,-1), 1.5, border_verdict),
        ('INNERGRID', (0,0), (-1,-1), 0.5, border_verdict),
        ('PADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(verdict_table)
    
    movie_details = inputs.get('movie_details', '').strip()
    if movie_details:
        synopsis_style = ParagraphStyle(
            'SynopsisText',
            parent=body_style,
            fontName='Helvetica-Oblique',
            fontSize=8,
            leading=11,
            textColor=colors.HexColor('#475569')
        )
        synopsis_box_data = [
            [Paragraph(f"<b>Storyline & Synopsis:</b> {movie_details}", synopsis_style)]
        ]
        syn_table = Table(synopsis_box_data, colWidths=[540])
        syn_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
            ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
            ('PADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(Spacer(1, 6))
        story.append(syn_table)
    
    story.append(Spacer(1, 10))
    
    # Section 2: Input Specifications & Context Audit
    story.append(Paragraph("I. Pre-Release Feature Specifications & Audit", h1_style))
    
    director_val = inputs.get('director_writer', 'None')
    lead_val = inputs.get('lead_cast', 'None')
    music_val = inputs.get('music_director', 'None')
    
    spec_data = [
        [Paragraph("Feature / Parameter", bold_body_style), Paragraph("Supplied Input Value", bold_body_style), Paragraph("Analytical Category / Impact", bold_body_style)],
        [Paragraph("Project Title", body_style), Paragraph(movie_title, bold_body_style), Paragraph("Entity Identifier", body_style)],
        [Paragraph("Production Budget", body_style), Paragraph(f"${budget_val:,.0f}", bold_body_style), Paragraph(f"Tier: {results.get('feature_summary', {}).get('budget_tier', 'N/A')}", body_style)],
        [Paragraph("Target 2.0x Revenue", body_style), Paragraph(f"${target_rev:,.0f}", bold_body_style), Paragraph("Viability Hurdle", body_style)],
        [Paragraph("Primary Genre", body_style), Paragraph(str(inputs.get('primary_genre', 'N/A')), body_style), Paragraph("Core Thematic Factor", body_style)],
        [Paragraph("Expected Runtime", body_style), Paragraph(f"{inputs.get('runtime', 0)} mins", body_style), Paragraph("Pacing / Slot Efficiency", body_style)],
        [Paragraph("Planned Release Window", body_style), Paragraph(str(inputs.get('release_date', 'N/A')), body_style), Paragraph(f"Season: {results.get('feature_summary', {}).get('release_season', 'N/A')}", body_style)],
        [Paragraph("Original Language", body_style), Paragraph("English" if inputs.get('is_english') else "Non-English", body_style), Paragraph("Market Reach Factor", body_style)],
        [Paragraph("Major Studio Backed", body_style), Paragraph("Yes" if inputs.get('major_studio') else "No", body_style), Paragraph("Distribution Scale", body_style)],
        [Paragraph("US Production Country", body_style), Paragraph("Yes" if inputs.get('is_us_production') else "No", body_style), Paragraph("Domestic Market Origin", body_style)],
        [Paragraph("Co-Production Partners", body_style), Paragraph(f"{inputs.get('num_production_companies', 0)} Studios", body_style), Paragraph("Financing Distribution", body_style)],
        [Paragraph("Keywords / Narrative Tags", body_style), Paragraph(f"{inputs.get('num_keywords', 0)} Tags", body_style), Paragraph("Topical Market Relevance", body_style)],
        [Paragraph("Director & Writer", body_style), Paragraph(director_val if director_val else "None", body_style), Paragraph("Contextual Metadata", body_style)],
        [Paragraph("Lead Cast (Stars)", body_style), Paragraph(lead_val if lead_val else "None", body_style), Paragraph("Contextual Metadata", body_style)],
        [Paragraph("Music Director", body_style), Paragraph(music_val if music_val else "None", body_style), Paragraph("Contextual Metadata", body_style)],
    ]
    
    spec_table = Table(spec_data, colWidths=[150, 190, 200])
    spec_table_styles = [
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f1f5f9')),
        ('PADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]
    # Alternating row colors
    for r in range(1, len(spec_data)):
        if r % 2 == 0:
            spec_table_styles.append(('BACKGROUND', (0, r), (-1, r), colors.HexColor('#f8fafc')))
    spec_table.setStyle(TableStyle(spec_table_styles))
    story.append(spec_table)
    story.append(Spacer(1, 10))
    
    # Section 3: Model Technical Context & Methodology
    story.append(Paragraph("II. Classification Architecture & Methodology", h1_style))
    
    tech_data = [
        [Paragraph("Classifier Algorithm", bold_body_style), Paragraph(str(results.get('model_used', 'Tuned Random Forest Classifier')), body_style)],
        [Paragraph("Pre-Release Isolation", bold_body_style), Paragraph("Strict Pre-Release Feature Isolation (Excludes post-release vote counts, ratings, and runtime popularity)", body_style)],
        [Paragraph("Commercial Hurdle", bold_body_style), Paragraph("ROI &ge; 2.0x (Global Box Office Revenue &ge; 200% of Production Budget)", body_style)],
        [Paragraph("Model Performance Benchmark", bold_body_style), Paragraph("Test Accuracy: ~61.55% | Balanced F1-Score: ~66.01% (TMDb 5000 Benchmark)", body_style)],
    ]
    
    tech_table = Table(tech_data, colWidths=[160, 380])
    tech_table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#f8fafc')),
        ('PADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(tech_table)
    story.append(Spacer(1, 10))
    
    # Disclaimer
    disclaimer_style = ParagraphStyle(
        'DisclaimerText',
        parent=body_style,
        fontName='Helvetica-Oblique',
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor('#64748b')
    )
    story.append(Paragraph(f"<b>Notice & Disclaimer:</b> {results.get('disclaimer', 'Algorithmic decision support system. For planning purposes only.')}", disclaimer_style))
    
    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes


def generate_prediction_json(inputs: dict, results: dict) -> str:
    """
    Generate structured, machine-readable JSON export for a prediction result.
    """
    import json
    movie_title = inputs.get("movie_title", "Film Project Forecast")
    movie_details = inputs.get("movie_details", "")
    export_dict = {
        "report_id": f"CIN-{datetime.date.today().strftime('%Y%m%d')}-{abs(hash(movie_title)) % 10000:04d}",
        "export_timestamp": datetime.datetime.now().isoformat(),
        "project_title": movie_title,
        "movie_details": movie_details,
        "prediction_summary": {
            "is_commercially_viable": results.get("is_successful", False),
            "verdict": "Commercially Viable (ROI >= 2.0x)" if results.get("is_successful") else "Commercial Risk Detected (ROI < 2.0x)",
            "success_probability_percent": results.get("success_probability"),
            "unsuccessful_probability_percent": results.get("unsuccessful_probability"),
            "confidence_level": results.get("confidence_level"),
            "model_algorithm": results.get("model_used", "Random Forest Classifier"),
            "target_roi_threshold": ">= 2.0x Production Budget",
            "production_budget_usd": inputs.get("budget", 0),
            "minimum_target_revenue_usd": inputs.get("budget", 0) * 2.0
        },
        "input_features": inputs,
        "feature_summary": results.get("feature_summary", {}),
        "disclaimer": results.get("disclaimer")
    }
    def _json_serial(obj):
        if hasattr(obj, 'item'):
            return obj.item()
        if isinstance(obj, (datetime.date, datetime.datetime)):
            return obj.isoformat()
        if hasattr(obj, '__int__') and not isinstance(obj, bool):
            return int(obj)
        if hasattr(obj, '__float__'):
            return float(obj)
        return str(obj)

    return json.dumps(export_dict, indent=2, default=_json_serial)


def generate_prediction_csv(inputs: dict, results: dict) -> str:
    """
    Generate tabular CSV export for a prediction result.
    """
    import csv
    output = io.StringIO()
    writer = csv.writer(output)
    movie_title = inputs.get("movie_title", "Film Project Forecast")
    movie_details = inputs.get("movie_details", "")
    budget_val = inputs.get("budget", 0)
    
    writer.writerow(["Parameter / Metric", "Value", "Analytical Context"])
    writer.writerow(["Project Title", movie_title, "Entity Identifier"])
    if movie_details:
        writer.writerow(["Movie Details & Synopsis", movie_details, "Narrative Context"])
    writer.writerow(["Forecast Verdict", "Commercially Viable (ROI >= 2.0x)" if results.get("is_successful") else "Commercial Risk Detected", "Decision Outcome"])
    writer.writerow(["Success Probability (%)", f"{results.get('success_probability')}%", "Model Forecast"])
    writer.writerow(["Unsuccessful Probability (%)", f"{results.get('unsuccessful_probability')}%", "Model Forecast"])
    writer.writerow(["Confidence Level", results.get("confidence_level", ""), "Model Metric"])
    writer.writerow(["Production Budget ($)", f"${budget_val:,.0f}", f"Tier: {results.get('feature_summary', {}).get('budget_tier', 'N/A')}"])
    writer.writerow(["Target 2.0x Revenue Threshold ($)", f"${budget_val * 2:,.0f}", "Viability Hurdle"])
    writer.writerow(["Primary Genre", inputs.get("primary_genre", ""), "Categorical Feature"])
    writer.writerow(["Expected Runtime (mins)", inputs.get("runtime", ""), "Numerical Feature"])
    writer.writerow(["Planned Release Date", inputs.get("release_date", ""), f"Season: {results.get('feature_summary', {}).get('release_season', 'N/A')}"])
    writer.writerow(["Original Language", "English" if inputs.get("is_english") else "Non-English", "Binary Flag"])
    writer.writerow(["Major Studio Backed", "Yes" if inputs.get("major_studio") else "No", "Binary Flag"])
    writer.writerow(["US Production Country", "Yes" if inputs.get("is_us_production") else "No", "Binary Flag"])
    writer.writerow(["Production Companies Count", inputs.get("num_production_companies", ""), "Numerical Feature"])
    writer.writerow(["Keywords Count", inputs.get("num_keywords", ""), "Numerical Feature"])
    writer.writerow(["Director & Writer", inputs.get("director_writer", "None"), "Contextual Metadata"])
    writer.writerow(["Lead Cast", inputs.get("lead_cast", "None"), "Contextual Metadata"])
    writer.writerow(["Music Director", inputs.get("music_director", "None"), "Contextual Metadata"])
    writer.writerow(["Model Algorithm", results.get("model_used", "Random Forest Classifier"), "Architecture"])
    writer.writerow(["Export Timestamp", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "Audit Trail"])
    return output.getvalue()


def generate_analytics_pdf(summary_metrics: dict, plot_buffers: list) -> bytes:
    """
    Generate a professional academic PDF report for dataset analytics containing metrics and plot images.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )
    
    story = []
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#0f172a'),
        spaceAfter=6
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=20
    )
    
    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#1e293b'),
        spaceBefore=15,
        spaceAfter=10
    )
    
    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=14,
        textColor=colors.HexColor('#334155')
    )
    
    bold_body_style = ParagraphStyle(
        'BoldBodyTextCustom',
        parent=body_style,
        fontName='Helvetica-Bold'
    )

    # Document Header
    story.append(Paragraph("CINEMETRICS DATA ANALYTICS REPORT", title_style))
    story.append(Paragraph(f"TMDb Historical Dataset Analysis / Generated on {datetime.date.today().strftime('%B %d, %Y')}", subtitle_style))
    story.append(Spacer(1, 10))
    
    # Section 1: KPI Summary Table
    story.append(Paragraph("I. Dataset High-Level Metrics", h1_style))
    kpi_data = [
        [Paragraph("Total Movies Analyzed", bold_body_style), Paragraph("Historical Success Rate (ROI >= 2.0x)", bold_body_style)],
        [Paragraph(f"{summary_metrics.get('total_movies', 3160):,}", body_style), Paragraph(f"{summary_metrics.get('success_rate', 0.5665):.1%}", body_style)],
        [Paragraph("Average Production Budget", bold_body_style), Paragraph("Average Worldwide Revenue", bold_body_style)],
        [Paragraph(f"${summary_metrics.get('avg_budget', 35.8):.1f}M", body_style), Paragraph(f"${summary_metrics.get('avg_revenue', 104.3):.1f}M", body_style)],
    ]
    
    kpi_table = Table(kpi_data, colWidths=[265, 265])
    kpi_table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#f8fafc')),
        ('BACKGROUND', (0,2), (-1,2), colors.HexColor('#f8fafc')),
        ('PADDING', (0,0), (-1,-1), 10),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(kpi_table)
    story.append(Spacer(1, 20))
    
    # Section 2: Visualizations
    story.append(Paragraph("II. Distribution & Success Rate Visualizations", h1_style))
    
    # Append plots side-by-side or stacked
    for buf in plot_buffers:
        try:
            # We wrap the BytesIO buffer as a reportlab Image
            img = Image(buf, width=420, height=220)
            story.append(img)
            story.append(Spacer(1, 15))
        except Exception as e:
            story.append(Paragraph(f"[Visualization rendering failed: {e}]", body_style))
            
    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes
