from fpdf import FPDF
import re

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        # Match the title from your audit documents
        self.cell(0, 10, 'Architecture Review - FlutterBase', 0, 1, 'C')
        self.set_font('Arial', 'I', 10)
        self.cell(0, 10, 'Prepared by: Senior Flutter Architect | 2026-04-11', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def sanitize_for_pdf(text):
    """Sanitizes unicode characters to prevent Latin-1 encoding errors."""
    replacements = {
        '\u2011': '-', '\u2013': '-', '\u2014': '--',
        '\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"',
        '\u2022': '*', '\u2122': '(TM)', '\u00a0': ' ',
    }
    for unicode_char, ascii_char in replacements.items():
        text = text.replace(unicode_char, ascii_char)
    return text.encode('latin-1', 'ignore').decode('latin-1')

def generate_pdf(report_text):
    pdf = PDFReport()
    pdf.add_page()
    pdf.set_font("Arial", size=10)

    clean_report = sanitize_for_pdf(report_text)
    lines = clean_report.split('\n')

    for line in lines:
        line = line.strip()
        if not line:
            pdf.ln(4)
            continue

        # 1. TABLE LOGIC (Aligned with Evidence/Interpretation and Layer/Implementation tables)
        if line.startswith('|'):
            # Split and filter out empty columns from the pipe markers
            cols = [c.strip() for c in line.split('|') if c.strip()]

            # Skip Markdown separators like |---|---|
            if not cols or all(re.match(r'^[:\s\-]+$', c) for c in cols):
                continue

            num_cols = len(cols)
            # Standard page width minus margins
            page_width = pdf.w - 20

            # Custom column widths based on your audit's typical two or three column structure
            if num_cols == 2:
                col_widths = [page_width * 0.4, page_width * 0.6]
            elif num_cols == 3:
                col_widths = [page_width * 0.25, page_width * 0.35, page_width * 0.4]
            else:
                col_widths = [page_width / num_cols] * num_cols

            start_x = pdf.get_x()
            start_y = pdf.get_y()
            max_y = start_y

            for i, col in enumerate(cols):
                pdf.set_xy(start_x + sum(col_widths[:i]), start_y)

                # Header Styling (Grey background for headers identified in your PDF)
                is_header = any(k in col for k in ["Evidence", "Interpretation", "Layer", "Implementation", "Package", "Action"])
                if is_header:
                    pdf.set_fill_color(230, 230, 230)
                    pdf.set_font("Arial", 'B', 9)
                    pdf.multi_cell(col_widths[i], 8, col, border=1, align='C', fill=True)
                else:
                    pdf.set_fill_color(255, 255, 255)
                    pdf.set_font("Arial", size=9)
                    pdf.multi_cell(col_widths[i], 7, col, border=1, align='L')

                if pdf.get_y() > max_y:
                    max_y = pdf.get_y()

            pdf.set_y(max_y)

        # 2. HEADING LOGIC (Aligned with ## sections in markup)
        elif line.startswith('#'):
            level = line.count('#')
            pdf.ln(6)
            # Size mapping: # -> 16, ## -> 14, ### -> 12
            size = 18 - (level * 2)
            pdf.set_font("Arial", 'B', max(12, size))
            pdf.multi_cell(0, 10, line.replace('#', '').strip())
            pdf.ln(2)
            pdf.set_font("Arial", size=10)

        # 3. REGULAR TEXT / LISTS
        else:
            pdf.set_font("Arial", size=10)
            # Handle bullet points
            if line.startswith('*') or line.startswith('-'):
                pdf.set_x(15)
            pdf.multi_cell(0, 6, line)

    return pdf.output(dest='S').encode('latin-1')