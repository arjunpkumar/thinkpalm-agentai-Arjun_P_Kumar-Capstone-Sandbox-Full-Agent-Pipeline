from fpdf import FPDF

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Flutter Architecture Review', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def sanitize_for_pdf(text):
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
            pdf.ln(2)
            continue

        # 1. FIXED TABLE LOGIC: Handles multiple columns and text wrapping
        if line.startswith('|'):
            cols = [c.strip() for c in line.split('|') if c.strip()]
            if not cols or all(set(c).issubset({'-', ' ', ':'}) for c in cols):
                continue

            num_cols = len(cols)
            col_width = (pdf.w - 20) / num_cols

            # Record current position
            start_x = pdf.get_x()
            start_y = pdf.get_y()
            max_y = start_y

            # Draw cells for this row
            for i, col in enumerate(cols):
                pdf.set_xy(start_x + (i * col_width), start_y)

                # Header formatting
                if any(k in line for k in ["Evidence", "Interpretation", "Layer", "Findings", "Component"]):
                    pdf.set_fill_color(240, 240, 240)
                    pdf.set_font("Arial", 'B', 9)
                    pdf.multi_cell(col_width, 8, col, border=1, align='C', fill=True)
                else:
                    pdf.set_fill_color(255, 255, 255)
                    pdf.set_font("Arial", size=8)
                    pdf.multi_cell(col_width, 6, col, border=1, align='L')

                # Keep track of the tallest cell in the row
                if pdf.get_y() > max_y:
                    max_y = pdf.get_y()

            # Reset Y to the bottom of the tallest cell for the next row
            pdf.set_y(max_y)

        # 2. HEADING LOGIC
        elif line.startswith('#'):
            level = line.count('#')
            pdf.ln(4)
            size = 14 if level == 1 else 12
            pdf.set_font("Arial", 'B', size)
            pdf.multi_cell(0, 10, line.replace('#', '').strip())
            pdf.set_font("Arial", size=10)

        # 3. REGULAR PROSE
        else:
            pdf.set_font("Arial", size=10)
            pdf.multi_cell(0, 6, line)

    return pdf.output(dest='S').encode('latin-1')