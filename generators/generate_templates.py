from fpdf import FPDF
import os

class WorksheetPDF(FPDF):
    def header(self):
        # Logo
        logo_path = "/home/team/shared/branding/logo.png"
        if os.path.exists(logo_path):
            self.image(logo_path, 10, 8, 20)
        
        self.set_font("helvetica", "B", 16)
        self.set_text_color(0, 86, 179) # Primary Blue
        self.cell(30) # Space for logo
        self.cell(0, 10, "Worksheet Scout", ln=False)
        
        # Student Info
        self.set_font("helvetica", "", 10)
        self.set_text_color(52, 58, 64) # Dark Gray
        self.set_x(-70)
        self.cell(0, 5, "Name: ____________________", ln=True)
        self.set_x(-70)
        self.cell(0, 5, "Date: ____________________", ln=True)
        self.set_x(-70)
        self.cell(0, 5, "Grade: ___________________", ln=True)
        
        # Line break
        self.set_draw_color(0, 86, 179)
        self.line(10, 32, 200, 32)
        self.ln(15)

    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.set_text_color(108, 117, 125)
        self.cell(0, 10, f"© Worksheet Scout - Educational Resources | Page {self.page_no()}", align="C")

def create_template(filename, title, is_answer_key=False):
    pdf = WorksheetPDF()
    pdf.add_page()
    
    if is_answer_key:
        pdf.set_fill_color(255, 140, 0) # Secondary Orange
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("helvetica", "B", 12)
        pdf.cell(40, 10, "ANSWER KEY", ln=True, fill=True, align="C")
        pdf.ln(5)

    pdf.set_text_color(255, 140, 0) # Secondary Orange
    pdf.set_font("helvetica", "B", 12)
    pdf.cell(0, 10, "Grade [Level]", align="C", ln=True)
    
    pdf.set_text_color(0, 86, 179) # Primary Blue
    pdf.set_font("helvetica", "B", 24)
    pdf.cell(0, 15, title, align="C", ln=True)
    pdf.ln(5)
    
    # Instructions
    pdf.set_fill_color(248, 249, 250)
    pdf.set_text_color(52, 58, 64)
    pdf.set_font("helvetica", "B", 11)
    pdf.cell(0, 10, "Instructions:", fill=True, ln=True)
    pdf.set_font("helvetica", "I", 11)
    pdf.multi_cell(0, 10, "[Enter instructions here. E.g., Read each question carefully and write your answer in the space provided.]", fill=True)
    pdf.ln(10)
    
    # Content Area
    pdf.set_font("helvetica", "B", 12)
    pdf.set_text_color(0, 86, 179)
    for i in range(1, 4):
        pdf.cell(10, 10, f"{i}.", ln=False)
        pdf.set_text_color(52, 58, 64)
        pdf.set_font("helvetica", "", 12)
        pdf.cell(0, 10, "[Sample Question Text?]", ln=True)
        if is_answer_key:
            pdf.set_font("helvetica", "B", 12)
            pdf.set_text_color(0, 86, 179)
            pdf.cell(10)
            pdf.cell(0, 10, "[Correct Answer Here]", ln=True)
        else:
            pdf.ln(10)
            pdf.line(20, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(5)
        pdf.set_text_color(0, 86, 179)
        pdf.set_font("helvetica", "B", 12)

    pdf.output(filename)

if __name__ == "__main__":
    create_template("/home/team/shared/templates/worksheet-template.pdf", "[Worksheet Title]")
    create_template("/home/team/shared/templates/answer-key-template.pdf", "[Worksheet Title]", is_answer_key=True)
