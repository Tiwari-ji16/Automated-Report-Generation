from fpdf import FPDF

pdf = FPDF()
pdf.add_page()

pdf.set_font("Arial", size=12)

pdf.cell(200, 10, txt="Student Report", ln=True, align='C')
pdf.ln(10)

pdf.cell(200, 10, txt="Name: Shivani Tiwari", ln=True)
pdf.cell(200, 10, txt="Course: B.Sc Biology", ln=True)
pdf.cell(200, 10, txt="Marks: 82%", ln=True)

pdf.output("student_report.pdf")
