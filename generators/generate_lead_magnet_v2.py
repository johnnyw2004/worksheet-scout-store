from fpdf import FPDF
import os

class WorksheetPDF(FPDF):
    def __init__(self, title, grade, instructions):
        super().__init__()
        self.worksheet_title = title
        self.grade_level = grade
        self.instructions = instructions
        self.is_answer_key = False

    def header(self):
        logo_path = "/home/team/shared/branding/logo.png"
        mascot_path = "/home/team/shared/branding/scout-mascot.png"
        if os.path.exists(logo_path): self.image(logo_path, 10, 8, 20)
        if os.path.exists(mascot_path): self.image(mascot_path, 180, 8, 20)
        self.set_font("helvetica", "B", 16)
        self.set_text_color(0, 86, 179)
        self.set_y(10); self.set_x(35)
        self.cell(0, 10, "Worksheet Scout")
        self.set_font("helvetica", "", 10)
        self.set_text_color(52, 58, 64)
        self.set_x(-70)
        self.cell(0, 5, "Name: ____________________", new_x="LMARGIN", new_y="NEXT")
        self.set_x(-70)
        self.cell(0, 5, "Date: ____________________", new_x="LMARGIN", new_y="NEXT")
        self.set_x(-70)
        self.cell(0, 5, f"Grade: {self.grade_level}", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(0, 86, 179)
        self.line(10, 32, 200, 32)
        self.ln(15)
        if self.is_answer_key:
            self.set_fill_color(255, 140, 0); self.set_text_color(255, 255, 255)
            self.set_font("helvetica", "B", 12)
            self.cell(40, 8, "ANSWER KEY", new_x="LMARGIN", new_y="NEXT", fill=True, align="C")
            self.ln(2)
        self.set_text_color(255, 140, 0); self.set_font("helvetica", "B", 12)
        self.cell(0, 8, f"Grade {self.grade_level}", align="C", new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 86, 179); self.set_font("helvetica", "B", 24)
        self.cell(0, 12, self.worksheet_title, align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(5)
        self.set_fill_color(248, 249, 250); self.set_text_color(52, 58, 64)
        self.set_font("helvetica", "B", 11)
        self.cell(0, 8, "Instructions:", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.set_font("helvetica", "I", 11)
        self.multi_cell(0, 8, self.instructions, fill=True)
        self.ln(5)

    def footer(self):
        self.set_y(-15); self.set_font("helvetica", "I", 8); self.set_text_color(108, 117, 125)
        key_text = " - ANSWER KEY" if self.is_answer_key else ""
        self.cell(0, 10, f"© Worksheet Scout - Educational Resources{key_text} | Page {self.page_no()}", align="C")

def add_passage(pdf, title, passage, questions, answers, is_key=False):
    pdf.worksheet_title = title
    pdf.instructions = "Read the passage three times. Color a star each time you read. Then answer the questions."
    pdf.is_answer_key = is_key
    pdf.add_page()
    pdf.set_font("helvetica", "", 14)
    pdf.multi_cell(0, 10, passage, border=1, align='L'); pdf.ln(5)
    pdf.set_font("helvetica", "B", 12)
    pdf.cell(50, 10, "Fluency Check: "); [pdf.cell(10, 10, "[STAR] ") for _ in range(3)]; pdf.ln(15)
    pdf.set_text_color(0, 86, 179); pdf.set_font("helvetica", "B", 12)
    for i, q in enumerate(questions):
        pdf.cell(0, 10, f"{i+1}. {q}", new_x="LMARGIN", new_y="NEXT")
        if is_key:
            pdf.set_font("helvetica", "BI", 12); pdf.set_text_color(0, 86, 179)
            pdf.cell(0, 10, f"Answer: {answers[i]}", new_x="LMARGIN", new_y="NEXT")
        else:
            pdf.line(10, pdf.get_y() + 5, 200, pdf.get_y() + 5); pdf.ln(10)
        pdf.set_text_color(0, 86, 179); pdf.set_font("helvetica", "B", 12)

def add_mapping(pdf, words, is_key=False):
    pdf.worksheet_title = "CVC Word Mapping"
    pdf.instructions = "Look at the picture. Say the word. Tap the sounds. Write the letters in the boxes."
    pdf.is_answer_key = is_key
    pdf.add_page()
    for word in words:
        pdf.set_draw_color(200, 200, 200)
        pdf.rect(15, pdf.get_y(), 30, 30)
        pdf.set_xy(15, pdf.get_y() + 10); pdf.set_font("helvetica", "B", 10)
        pdf.cell(30, 10, "[PICTURE]", align="C")
        pdf.set_xy(55, pdf.get_y() - 10)
        for char in word:
            pdf.rect(pdf.get_x(), pdf.get_y() + 5, 20, 20)
            if is_key:
                pdf.set_font("helvetica", "B", 14); pdf.set_text_color(0, 86, 179)
                pdf.text(pdf.get_x() + 7, pdf.get_y() + 18, char.upper())
            pdf.set_x(pdf.get_x() + 25)
        pdf.set_xy(140, pdf.get_y() + 20); pdf.line(pdf.get_x(), pdf.get_y(), pdf.get_x() + 50, pdf.get_y())
        if is_key:
            pdf.set_font("helvetica", "B", 14); pdf.set_text_color(0, 86, 179)
            pdf.text(pdf.get_x() + 15, pdf.get_y() - 2, word.upper())
        pdf.set_xy(10, pdf.get_y() + 20); pdf.ln(15)

def add_fluency(pdf, words, is_key=False):
    pdf.worksheet_title = "CVC Fluency Drill"
    pdf.instructions = "Read the words as fast as you can. Color a circle for each row completed."
    pdf.is_answer_key = is_key
    pdf.add_page()
    pdf.set_font("helvetica", "B", 20); pdf.set_text_color(52, 58, 64)
    rows = [words[i:i+5] for i in range(0, len(words), 5)]
    for row in rows:
        pdf.cell(20, 20, "[O]", align="C")
        pdf.set_font("helvetica", "B", 18)
        for word in row: pdf.cell(30, 20, word, align="C")
        pdf.ln(25)

def add_cvc_practice(pdf, words, is_key=False):
    pdf.worksheet_title = "CVC Matching"
    pdf.instructions = "Read the word and draw a line to the matching picture."
    pdf.is_answer_key = is_key
    pdf.add_page()
    for word in words:
        pdf.set_font("helvetica", "B", 16); pdf.cell(60, 20, word, new_x="RIGHT", new_y="TOP"); pdf.cell(80)
        pdf.rect(pdf.get_x(), pdf.get_y(), 20, 20)
        pdf.set_font("helvetica", "", 8); pdf.text(pdf.get_x()+2, pdf.get_y()+12, "[PICTURE]"); pdf.ln(25)
        if is_key:
            pdf.set_draw_color(255, 140, 0); pdf.line(40, pdf.get_y()-15, 145, pdf.get_y()-15); pdf.set_draw_color(0, 86, 179)

def add_pa(pdf, exercises, is_key=False):
    pdf.worksheet_title = "Beginning Sounds"
    pdf.instructions = "Say the name of the picture. Circle the sound you hear at the beginning."
    pdf.is_answer_key = is_key
    pdf.add_page()
    for item, options, correct in exercises:
        pdf.rect(20, pdf.get_y(), 30, 30); pdf.text(25, pdf.get_y()+15, "[PICTURE]")
        pdf.set_xy(60, pdf.get_y()+10); pdf.set_font("helvetica", "B", 18)
        for opt in options:
            if is_key and opt == correct:
                pdf.set_text_color(255, 140, 0); pdf.cell(20, 10, opt, align="C"); pdf.set_text_color(0, 86, 179)
            else: pdf.cell(20, 10, opt, align="C")
        pdf.ln(30)

def generate_sample_cover(output_path):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_draw_color(0, 86, 179); pdf.set_line_width(2); pdf.rect(5, 5, 200, 287)
    logo_path = "/home/team/shared/branding/logo.png"
    if os.path.exists(logo_path): pdf.image(logo_path, 80, 20, 50)
    pdf.set_y(80); pdf.set_font("helvetica", "B", 36); pdf.set_text_color(0, 86, 179); pdf.cell(0, 20, "Worksheet Scout", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("helvetica", "B", 38); pdf.set_text_color(255, 140, 0); pdf.multi_cell(0, 20, "Science of Reading\nPhonics Sample\nK-1st Grade", align="C")
    pdf.ln(10); pdf.set_font("helvetica", "B", 24); pdf.set_text_color(0, 86, 179); pdf.cell(0, 20, "FREE SAMPLE PACK", align="C", new_x="LMARGIN", new_y="NEXT")
    mascot_path = "/home/team/shared/branding/scout-mascot.png"
    if os.path.exists(mascot_path): pdf.image(mascot_path, 75, 180, 60)
    pdf.set_y(240); pdf.set_font("helvetica", "B", 16); pdf.set_text_color(52, 58, 64); pdf.cell(0, 10, "5 NO-PREP WORKSHEETS", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("helvetica", "B", 18); pdf.set_text_color(0, 86, 179); pdf.cell(0, 10, "Get the full 30+ page Mega Bundle!", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.output(output_path)

if __name__ == "__main__":
    base_dir = "/home/team/shared/worksheets/sor-phonics-bundle/free-sample"
    os.makedirs(base_dir, exist_ok=True)
    
    # 1. Cover
    generate_sample_cover(f"{base_dir}/free-sample-cover.pdf")
    
    # 2. Worksheets
    pdf_ws = WorksheetPDF("", "K-1", "")
    add_passage(pdf_ws, "The Cat on the Mat", "The cat is on the mat. The cat is fat. The cat had a nap on the mat.", ["Where is the cat?", "Is the cat fat?", "What did the cat do?"], ["on the mat", "yes", "had a nap"])
    add_mapping(pdf_ws, ["cat", "mat", "bat"])
    add_cvc_practice(pdf_ws, ["cat", "pig", "dog"])
    add_fluency(pdf_ws, ["cat", "mat", "bat", "rat", "sat", "hat", "fat", "pat", "sap", "tap"])
    add_pa(pdf_ws, [("Apple", ["A", "B", "C"], "A")])
    pdf_ws.output(f"{base_dir}/free-sample-worksheets.pdf")
    
    # 3. Answer Keys
    pdf_ak = WorksheetPDF("", "K-1", "")
    pdf_ak.is_answer_key = True
    add_passage(pdf_ak, "The Cat on the Mat", "The cat is on the mat. The cat is fat. The cat had a nap on the mat.", ["Where is the cat?", "Is the cat fat?", "What did the cat do?"], ["on the mat", "yes", "had a nap"], is_key=True)
    add_mapping(pdf_ak, ["cat", "mat", "bat"], is_key=True)
    add_cvc_practice(pdf_ak, ["cat", "pig", "dog"], is_key=True)
    add_fluency(pdf_ak, ["cat", "mat", "bat", "rat", "sat", "hat", "fat", "pat", "sap", "tap"], is_key=True)
    add_pa(pdf_ak, [("Apple", ["A", "B", "C"], "A")], is_key=True)
    pdf_ak.output(f"{base_dir}/free-sample-answer-keys.pdf")
