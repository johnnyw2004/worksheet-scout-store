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
        # Logo
        logo_path = "/home/team/shared/branding/logo.png"
        mascot_path = "/home/team/shared/branding/scout-mascot.png"
        if os.path.exists(logo_path):
            self.image(logo_path, 10, 8, 20)
        
        if os.path.exists(mascot_path):
            self.image(mascot_path, 180, 8, 20)
        
        self.set_font("helvetica", "B", 16)
        self.set_text_color(0, 86, 179) # Primary Blue
        self.set_y(10)
        self.set_x(35)
        self.cell(0, 10, "Worksheet Scout", ln=False)
        
        # Student Info
        self.set_font("helvetica", "", 10)
        self.set_text_color(52, 58, 64) # Dark Gray
        self.set_x(-70)
        self.cell(0, 5, "Name: ____________________", ln=True)
        self.set_x(-70)
        self.cell(0, 5, "Date: ____________________", ln=True)
        self.set_x(-70)
        self.cell(0, 5, f"Grade: {self.grade_level}", ln=True)
        
        # Line break
        self.set_draw_color(0, 86, 179)
        self.line(10, 32, 200, 32)
        self.ln(15)

        # Title Section
        if self.is_answer_key:
            self.set_fill_color(255, 140, 0) # Secondary Orange
            self.set_text_color(255, 255, 255)
            self.set_font("helvetica", "B", 12)
            self.cell(40, 8, "ANSWER KEY", ln=True, fill=True, align="C")
            self.ln(2)

        self.set_text_color(255, 140, 0) # Secondary Orange
        self.set_font("helvetica", "B", 12)
        self.cell(0, 8, f"Grade {self.grade_level}", align="C", ln=True)
        
        self.set_text_color(0, 86, 179) # Primary Blue
        self.set_font("helvetica", "B", 24)
        self.cell(0, 12, self.worksheet_title, align="C", ln=True)
        self.ln(5)
        
        # Instructions
        self.set_fill_color(248, 249, 250)
        self.set_text_color(52, 58, 64)
        self.set_font("helvetica", "B", 11)
        self.cell(0, 8, "Instructions:", fill=True, ln=True)
        self.set_font("helvetica", "I", 11)
        self.multi_cell(0, 8, self.instructions, fill=True)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.set_text_color(108, 117, 125)
        key_text = " - ANSWER KEY" if self.is_answer_key else ""
        self.cell(0, 10, f"© Worksheet Scout - Educational Resources{key_text} | Page {self.page_no()}", align="C")

def generate_cvc_mapping(output_path, word_list, is_key=False):
    """Generates a word mapping worksheet for CVC words."""
    pdf = WorksheetPDF("CVC Word Mapping", "K-1", "Look at the picture. Say the word. Tap the sounds. Write the letters in the boxes.")
    pdf.is_answer_key = is_key
    pdf.add_page()
    
    for word in word_list:
        if pdf.get_y() > 240:
            pdf.add_page()
        
        pdf.set_draw_color(200, 200, 200)
        # Placeholder for image
        pdf.rect(15, pdf.get_y(), 30, 30)
        pdf.set_font("helvetica", "B", 10)
        pdf.set_xy(15, pdf.get_y() + 10)
        pdf.cell(30, 10, "[PICTURE]", align="C")
        
        # Sound boxes (3 boxes for CVC)
        pdf.set_xy(55, pdf.get_y() - 10)
        for i, char in enumerate(word):
            pdf.rect(pdf.get_x(), pdf.get_y() + 5, 20, 20)
            if is_key:
                pdf.set_font("helvetica", "B", 14)
                pdf.set_text_color(0, 86, 179)
                pdf.text(pdf.get_x() + 7, pdf.get_y() + 18, char.upper())
            pdf.set_x(pdf.get_x() + 25)
        
        # Line for whole word
        pdf.set_xy(140, pdf.get_y() + 20)
        pdf.line(pdf.get_x(), pdf.get_y(), pdf.get_x() + 50, pdf.get_y())
        if is_key:
            pdf.set_font("helvetica", "B", 14)
            pdf.set_text_color(0, 86, 179)
            pdf.text(pdf.get_x() + 15, pdf.get_y() - 2, word.upper())
        
        pdf.set_xy(10, pdf.get_y() + 20)
        pdf.ln(15)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    pdf.output(output_path)

def generate_decodable_passage(output_path, title, passage, questions, answers, is_key=False):
    """Generates a decodable passage worksheet."""
    pdf = WorksheetPDF(title, "1st", "Read the passage three times. Color a star each time you read. Then answer the questions.")
    pdf.is_answer_key = is_key
    pdf.add_page()
    
    # Passage area
    pdf.set_fill_color(255, 255, 255)
    pdf.set_draw_color(0, 86, 179)
    pdf.set_font("helvetica", "", 14)
    pdf.multi_cell(0, 10, passage, border=1, align='L')
    pdf.ln(5)
    
    # Fluency stars
    pdf.set_font("helvetica", "B", 12)
    pdf.cell(50, 10, "Fluency Check: ")
    for i in range(3):
        pdf.cell(10, 10, "[STAR] ")
    pdf.ln(15)
    
    # Questions
    pdf.set_text_color(0, 86, 179)
    pdf.set_font("helvetica", "B", 12)
    for i, q in enumerate(questions):
        pdf.cell(0, 10, f"{i+1}. {q}", ln=True)
        if is_key:
            pdf.set_font("helvetica", "BI", 12)
            pdf.set_text_color(0, 86, 179)
            pdf.cell(0, 10, f"Answer: {answers[i]}", ln=True)
        else:
            pdf.line(10, pdf.get_y() + 5, 200, pdf.get_y() + 5)
            pdf.ln(10)
        pdf.set_text_color(0, 86, 179)
        pdf.set_font("helvetica", "B", 12)
        
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    pdf.output(output_path)

def generate_cover_page(output_path):
    pdf = FPDF()
    pdf.add_page()
    
    # Background or Border
    pdf.set_draw_color(0, 86, 179)
    pdf.set_line_width(2)
    pdf.rect(5, 5, 200, 287)
    
    # Logo
    logo_path = "/home/team/shared/branding/logo.png"
    if os.path.exists(logo_path):
        pdf.image(logo_path, 80, 20, 50)
    
    pdf.set_y(80)
    pdf.set_font("helvetica", "B", 36)
    pdf.set_text_color(0, 86, 179)
    pdf.cell(0, 20, "Worksheet Scout", align="C", ln=True)
    
    pdf.set_font("helvetica", "B", 48)
    pdf.set_text_color(255, 140, 0)
    pdf.multi_cell(0, 20, "SCIENCE OF READING\nPHONICS MEGA BUNDLE", align="C")
    
    pdf.ln(10)
    pdf.set_font("helvetica", "B", 24)
    pdf.set_text_color(0, 86, 179)
    pdf.cell(0, 20, "KINDERGARTEN & 1ST GRADE", align="C", ln=True)
    
    # Mascot
    mascot_path = "/home/team/shared/branding/scout-mascot.png"
    if os.path.exists(mascot_path):
        pdf.image(mascot_path, 75, 180, 60)
    
    pdf.set_y(250)
    pdf.set_font("helvetica", "B", 16)
    pdf.set_text_color(52, 58, 64)
    pdf.cell(0, 10, "100+ NO-PREP WORKSHEETS", align="C", ln=True)
    pdf.set_font("helvetica", "", 12)
    pdf.cell(0, 10, "Decodables | Word Mapping | Fluency | Phonics Fun", align="C", ln=True)
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    pdf.output(output_path)

if __name__ == "__main__":
    bundle_dir = "/home/team/shared/worksheets/ela/phonics/sor-mega-bundle-k-1"
    
    # Cover
    generate_cover_page(f"{bundle_dir}/00-cover-page.pdf")
    
    # 02-cvc-words
    generate_cvc_mapping(f"{bundle_dir}/02-cvc-words/cvc-mapping-short-a.pdf", ["cat", "mat", "bat", "rat", "sat"])
    generate_cvc_mapping(f"{bundle_dir}/02-cvc-words/cvc-mapping-short-a-key.pdf", ["cat", "mat", "bat", "rat", "sat"], is_key=True)
    
    generate_cvc_mapping(f"{bundle_dir}/02-cvc-words/cvc-mapping-short-e.pdf", ["hen", "pen", "men", "ten", "net"])
    generate_cvc_mapping(f"{bundle_dir}/02-cvc-words/cvc-mapping-short-e-key.pdf", ["hen", "pen", "men", "ten", "net"], is_key=True)
    
    # 03-digraphs
    passage_sh = "Josh had a fish. The fish was in a dish. Josh went to the shop to get a brush. He will rush back to the fish."
    questions_sh = ["What did Josh have?", "Where was the fish?", "What did Josh get at the shop?"]
    answers_sh = ["a fish", "in a dish", "a brush"]
    generate_decodable_passage(f"{bundle_dir}/03-digraphs/decodable-passage-sh.pdf", "Josh and His Fish", passage_sh, questions_sh, answers_sh)
    generate_decodable_passage(f"{bundle_dir}/03-digraphs/decodable-passage-sh-key.pdf", "Josh and His Fish", passage_sh, questions_sh, answers_sh, is_key=True)
    
    passage_ch = "Chip the champ has a chin. He can chat with Chet. Chet has a rich lunch. Chip and Chet will munch."
    questions_ch = ["Who is the champ?", "Who can Chip chat with?", "What does Chet have?"]
    answers_ch = ["Chip", "Chet", "a rich lunch"]
    generate_decodable_passage(f"{bundle_dir}/03-digraphs/decodable-passage-ch.pdf", "Chip the Champ", passage_ch, questions_ch, answers_ch)
    generate_decodable_passage(f"{bundle_dir}/03-digraphs/decodable-passage-ch-key.pdf", "Chip the Champ", passage_ch, questions_ch, answers_ch, is_key=True)
    
    # 04-blends
    passage_st = "Stan can step on a stump. He can stop at the stop sign. Stan has a fast sled. The sled is on the steep hill."
    questions_st = ["What can Stan step on?", "Where can he stop?", "What is on the steep hill?"]
    answers_st = ["a stump", "at the stop sign", "the sled"]
    generate_decodable_passage(f"{bundle_dir}/04-blends/decodable-passage-st.pdf", "Stan the Man", passage_st, questions_st, answers_st)
    generate_decodable_passage(f"{bundle_dir}/04-blends/decodable-passage-st-key.pdf", "Stan the Man", passage_st, questions_st, answers_st, is_key=True)
    
    # 05-cvce
    passage_ake = "Jake made a cake. He put it on a plate. Jake took the cake to the lake. He will bake a new cake."
    questions_ake = ["What did Jake make?", "Where did he put it?", "Where did Jake take the cake?"]
    answers_ake = ["a cake", "on a plate", "to the lake"]
    generate_decodable_passage(f"{bundle_dir}/05-cvce/decodable-passage-long-a.pdf", "Jake's Cake", passage_ake, questions_ake, answers_ake)
    generate_decodable_passage(f"{bundle_dir}/05-cvce/decodable-passage-long-a-key.pdf", "Jake's Cake", passage_ake, questions_ake, answers_ake, is_key=True)
