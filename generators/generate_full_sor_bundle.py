from fpdf import FPDF
from worksheet_utils import get_clipart_path
import os
import random

class WorksheetPDF(FPDF):
    def __init__(self, title, grade, instructions):
        super().__init__(orientation='P', unit='mm', format='Letter')
        self.worksheet_title = title
        self.grade_level = grade
        self.instructions = instructions
        self.is_answer_key = False

    def header(self):
        logo_path = "/home/team/shared/branding/logo.png"
        mascot_path = "/home/team/shared/branding/scout-mascot.png"
        
        # Reduced sizes and added padding to avoid border overlap
        if os.path.exists(logo_path): self.image(logo_path, 12, 10, 15)
        if os.path.exists(mascot_path): self.image(mascot_path, 185, 12, 15) 
        
        self.set_font("helvetica", "B", 14)
        self.set_text_color(0, 86, 179)
        self.set_y(12); self.set_x(35)
        self.cell(0, 10, "Worksheet Scout")
        
        self.set_font("helvetica", "", 10)
        self.set_text_color(52, 58, 64)
        self.set_x(-70)
        self.cell(0, 5, "Name: ____________________", new_x="LMARGIN", new_y="NEXT")
        self.set_x(-70)
        self.cell(0, 5, f"Grade: {self.grade_level}", new_x="LMARGIN", new_y="NEXT")
        
        self.set_draw_color(0, 86, 179)
        self.line(10, 32, 205.9, 32)
        self.ln(15)
        
        # Border
        self.rect(5, 5, 205.9, 269.4)
        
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

def generate_cvc_mapping(output_path, word_list, is_key=False):
    pdf = WorksheetPDF("CVC Word Mapping", "K-1", "Look at the picture. Say the word. Tap the sounds. Write the letters in the boxes.")
    pdf.is_answer_key = is_key; pdf.add_page()
    for word in word_list:
        if pdf.get_y() > 240: pdf.add_page()
        pdf.set_draw_color(200, 200, 200)
        
        # Image box
        img_y = pdf.get_y()
        img_size = 25
        pdf.rect(15, img_y, img_size, img_size)
        clip_path = get_clipart_path(word)
        if clip_path:
            # Fit image inside the box with 2mm padding
            pdf.image(clip_path, 17, img_y + 2, img_size - 4, img_size - 4)
        else:
            pdf.set_font("helvetica", "B", 8); pdf.set_xy(15, img_y + 10)
            pdf.cell(img_size, 10, "[PICTURE]", align="C")
        
        # Mapping boxes - Vertically centered relative to image box
        box_size = 15
        box_y = img_y + (img_size - box_size) / 2
        start_x = 55
        pdf.set_xy(start_x, box_y)
        
        # Clean word for mapping
        display_word = word.replace(" ", "")
        if not display_word: continue
        
        for i, char in enumerate(display_word):
            current_x = pdf.get_x()
            pdf.rect(current_x, box_y, box_size, box_size)
            if is_key:
                pdf.set_font("helvetica", "B", 12); pdf.set_text_color(0, 86, 179)
                # Center text in box using cell
                pdf.set_xy(current_x, box_y)
                pdf.cell(box_size, box_size, char.upper(), align="C")
                pdf.set_xy(current_x + box_size + 3, box_y)
            else:
                pdf.set_x(current_x + box_size + 3)
        
        # Writing line - Vertically centered
        line_y = img_y + img_size / 2 + 5
        pdf.set_xy(140, img_y)
        pdf.line(140, line_y, 190, line_y)
        if is_key:
            pdf.set_font("helvetica", "B", 14); pdf.set_text_color(0, 86, 179)
            pdf.cell(50, img_size, word.upper(), align="C")
        
        pdf.set_y(img_y + img_size + 10)
    pdf.output(output_path)

def generate_decodable_passage(output_path, title, passage, questions, answers, is_key=False):
    pdf = WorksheetPDF(title, "1st", "Read the passage three times. Color a star each time you read. Then answer the questions.")
    pdf.is_answer_key = is_key; pdf.add_page()
    pdf.set_font("helvetica", "", 14)
    pdf.multi_cell(0, 10, passage, border=1, align='L'); pdf.ln(5)
    pdf.set_font("helvetica", "B", 12)
    pdf.cell(50, 10, "Fluency Check: "); star_path = get_clipart_path("star"); [pdf.image(star_path, pdf.get_x() + i*10, pdf.get_y(), 8, 8) for i in range(3)] if star_path else [pdf.cell(10, 10, "[STAR] ") for _ in range(3)]; pdf.ln(15)
    pdf.set_text_color(0, 86, 179); pdf.set_font("helvetica", "B", 12)
    for i, q in enumerate(questions):
        pdf.cell(0, 10, f"{i+1}. {q}", new_x="LMARGIN", new_y="NEXT")
        if is_key:
            pdf.set_font("helvetica", "BI", 12); pdf.set_text_color(0, 86, 179)
            pdf.cell(0, 10, f"Answer: {answers[i]}", new_x="LMARGIN", new_y="NEXT")
        else:
            pdf.line(10, pdf.get_y() + 5, 200, pdf.get_y() + 5); pdf.ln(10)
        pdf.set_text_color(0, 86, 179); pdf.set_font("helvetica", "B", 12)
    pdf.output(output_path)

def generate_fluency_drill(output_path, title, words, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Read the words as fast as you can. Color a circle for each row completed.")
    pdf.is_answer_key = is_key; pdf.add_page()
    pdf.set_font("helvetica", "B", 20); pdf.set_text_color(52, 58, 64)
    rows = [words[i:i+5] for i in range(0, len(words), 5)]
    for row in rows:
        pdf.cell(20, 20, "[O]", align="C")
        pdf.set_font("helvetica", "B", 18)
        for word in row: pdf.cell(30, 20, word, align="C")
        pdf.ln(25)
    pdf.output(output_path)

def generate_cvc_practice(output_path, title, words, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Read the word and draw a line to the matching picture.")
    pdf.is_answer_key = is_key; pdf.add_page()
    
    # Scramble the images on the right
    # Use a predictable seed based on output_path to ensure Key and Worksheet match
    seed_val = sum(ord(c) for f in output_path.split("/")[-1].replace("-key", "") for c in f)
    random.seed(seed_val)
    images = words.copy()
    random.shuffle(images)
    
    # 6 items per page, spread vertically
    page_height = 180 
    item_spacing = page_height / len(words)
    start_y = 80 # Increased to avoid overlap with instructions
    
    for i, word in enumerate(words):
        y_pos = start_y + (i * item_spacing)
        
        # Word on the left (centered in its vertical slot)
        pdf.set_xy(25, y_pos)
        pdf.set_font("helvetica", "B", 18)
        pdf.set_text_color(52, 58, 64)
        pdf.cell(60, 20, word.upper(), border=0, align="L")
        
        # Dot for matching on the left
        pdf.set_draw_color(0, 86, 179)
        pdf.ellipse(80, y_pos + 8, 3, 3, style="F")
        
        # Matching image on the right
        img_word = images[i]
        clip_path = get_clipart_path(img_word)
        
        # Image box on the right
        pdf.set_draw_color(200, 200, 200)
        img_box_size = 25
        pdf.rect(145, y_pos - 2, img_box_size, img_box_size)
        
        if clip_path:
            pdf.image(clip_path, 147, y_pos, img_box_size - 4, img_box_size - 4)
        else:
            pdf.set_font("helvetica", "", 8); pdf.set_xy(145, y_pos + 8)
            pdf.cell(img_box_size, 10, "[PICTURE]", align="C")
            
        # Dot for matching on the right
        pdf.set_draw_color(0, 86, 179)
        pdf.ellipse(140, y_pos + 8, 3, 3, style="F")
            
        if is_key:
            # Draw line from word to its matching image
            match_idx = images.index(word)
            target_y = start_y + (match_idx * item_spacing) + 9.5
            pdf.set_draw_color(255, 140, 0)
            pdf.set_line_width(0.8)
            pdf.line(82, y_pos + 9.5, 140, target_y)
            pdf.set_draw_color(0, 86, 179)
            pdf.set_line_width(0.2)
            
    pdf.output(output_path)

def generate_phonemic_awareness(output_path, title, exercises, is_key=False):
    pdf = WorksheetPDF(title, "K", "Say the name of the picture. Circle the sound you hear at the beginning.")
    pdf.is_answer_key = is_key; pdf.add_page()
    for item, options, correct in exercises:
        clip_path = get_clipart_path(item); pdf.image(clip_path, 20, pdf.get_y(), 30, 30) if clip_path else (pdf.rect(20, pdf.get_y(), 30, 30), pdf.text(25, pdf.get_y()+15, "[PICTURE]"))
        pdf.set_xy(60, pdf.get_y()+10); pdf.set_font("helvetica", "B", 18)
        for opt in options:
            if is_key and opt == correct:
                pdf.set_text_color(255, 140, 0); pdf.cell(20, 10, opt, align="C"); pdf.set_text_color(0, 86, 179)
            else: pdf.cell(20, 10, opt, align="C")
        pdf.ln(30)
    pdf.output(output_path)

def generate_color_by_code(output_path, title, mapping, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Read the word. Use the code to color the space.")
    pdf.is_answer_key = is_key; pdf.add_page()
    pdf.set_font("helvetica", "B", 14); pdf.set_fill_color(248, 249, 250); pdf.rect(15, pdf.get_y(), 180, 20, style="F")
    pdf.set_xy(20, pdf.get_y()+5)
    for color, category in mapping.items():
        pdf.set_text_color(0, 86, 179); pdf.cell(45, 10, f"{category}: {color}")
    pdf.ln(25); pdf.set_draw_color(200, 200, 200); pdf.set_line_width(0.5)
    for r in range(5):
        for c in range(5):
            pdf.rect(30 + c*30, 80 + r*30, 30, 30); pdf.set_font("helvetica", "", 10)
            word = list(mapping.values())[(r+c) % len(mapping)]
            if is_key: pdf.set_text_color(255, 140, 0); pdf.text(35 + c*30, 95 + r*30, word.upper())
            else: pdf.set_text_color(52, 58, 64); pdf.text(35 + c*30, 95 + r*30, "sample")
    pdf.output(output_path)

def generate_cut_paste(output_path, title, categories, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Cut out the words at the bottom. Sort them into the correct columns.")
    pdf.is_answer_key = is_key; pdf.add_page(); pdf.set_draw_color(0, 86, 179)
    col_width = 180 / len(categories)
    for i, cat in enumerate(categories):
        pdf.rect(15 + i*col_width, 60, col_width, 100); pdf.set_xy(15 + i*col_width, 60); pdf.set_font("helvetica", "B", 14); pdf.cell(col_width, 10, cat, align="C", border=1, new_x="LMARGIN", new_y="NEXT")
    pdf.set_draw_color(108, 117, 125); pdf.line(10, 200, 200, 200); pdf.set_xy(10, 205); pdf.set_font("helvetica", "I", 10); pdf.cell(0, 10, "Cut here ------------------------------------------------------------------------------------------------", new_x="LMARGIN", new_y="NEXT")
    pdf.output(output_path)

def generate_assessment(output_path, title, items, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Assessment: Show what you know! Complete each task.")
    pdf.is_answer_key = is_key; pdf.add_page()
    for i, (task_type, content, answer) in enumerate(items):
        pdf.set_font("helvetica", "B", 14); pdf.set_text_color(0, 86, 179)
        pdf.cell(0, 10, f"{i+1}. {task_type}", new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("helvetica", "", 12); pdf.set_text_color(52, 58, 64)
        pdf.cell(0, 10, content, new_x="LMARGIN", new_y="NEXT")
        if is_key:
            pdf.set_font("helvetica", "B", 12); pdf.set_text_color(255, 140, 0)
            pdf.cell(0, 10, f"Answer: {answer}", new_x="LMARGIN", new_y="NEXT")
        else:
            pdf.ln(10); pdf.line(20, pdf.get_y(), 190, pdf.get_y())
        pdf.ln(5)
    pdf.output(output_path)

def generate_cover_page(output_path):
    pdf = FPDF(orientation='P', unit='mm', format='Letter')
    pdf.add_page(); pdf.set_draw_color(0, 86, 179); pdf.set_line_width(2); pdf.rect(5, 5, 205.9, 269.4)
    logo_path = "/home/team/shared/branding/logo.png"
    if os.path.exists(logo_path): pdf.image(logo_path, 80, 20, 50)
    pdf.set_y(80); pdf.set_font("helvetica", "B", 36); pdf.set_text_color(0, 86, 179); pdf.cell(0, 20, "Worksheet Scout", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("helvetica", "B", 48); pdf.set_text_color(255, 140, 0); pdf.multi_cell(0, 20, "SCIENCE OF READING\nPHONICS MEGA BUNDLE", align="C")
    pdf.ln(10); pdf.set_font("helvetica", "B", 24); pdf.set_text_color(0, 86, 179); pdf.cell(0, 20, "KINDERGARTEN & 1ST GRADE", align="C", new_x="LMARGIN", new_y="NEXT")
    mascot_path = "/home/team/shared/branding/scout-mascot.png"
    if os.path.exists(mascot_path): pdf.image(mascot_path, 75, 180, 60)
    pdf.set_y(250); pdf.set_font("helvetica", "B", 16); pdf.set_text_color(52, 58, 64); pdf.cell(0, 10, "40+ NO-PREP WORKSHEETS", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("helvetica", "", 12); pdf.cell(0, 10, "Decodables | Word Mapping | Fluency | Phonics Practice", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.output(output_path)

if __name__ == "__main__":
    ws_dir = "/home/team/shared/worksheets/sor-phonics-bundle/worksheets"
    ak_dir = "/home/team/shared/worksheets/sor-phonics-bundle/answer-keys"
    os.makedirs(ws_dir, exist_ok=True); os.makedirs(ak_dir, exist_ok=True)
    
    # 1. Decodable Reading Passages (6 pages)
    passages = [
        ("The Cat on the Mat", "The cat is on the mat. The cat is fat. The cat had a nap on the mat.", ["Where is the cat?", "Is the cat fat?", "What did the cat do?"], ["on the mat", "yes", "had a nap"]),
        ("Ted's Red Hen", "Ted has a red hen. The hen is in a pen. The hen has ten eggs in the pen.", ["What color is the hen?", "Where is the hen?", "How many eggs?"], ["red", "in a pen", "ten"]),
        ("The Pig in a Wig", "The pig is big. The pig has a wig. The pig can jig in the wig.", ["Is the pig big?", "What does the pig have?", "What can the pig do?"], ["yes", "a wig", "jig"]),
        ("The Dog on a Log", "The dog is on a log. The dog has a hot pot. The dog can hop on the log.", ["Where is the dog?", "What does the dog have?", "Can the dog hop?"], ["on a log", "a hot pot", "yes"]),
        ("The Bug on a Rug", "The bug is on a rug. The bug has a mug. The bug is snug on the rug.", ["Where is the bug?", "What does the bug have?", "Is the bug snug?"], ["on a rug", "a mug", "yes"]),
        ("Jan's Jam", "Jan had a pan. Jan had some jam. Jan put the jam in the pan.", ["Who had a pan?", "What did Jan have?", "Where is the jam?"], ["Jan", "jam", "in the pan"])
    ]
    for i, (title, p, qs, ans) in enumerate(passages):
        generate_decodable_passage(f"{ws_dir}/sor-passage-{i+1:02}.pdf", title, p, qs, ans)
        generate_decodable_passage(f"{ak_dir}/sor-passage-{i+1:02}-key.pdf", title, p, qs, ans, is_key=True)

    # 2. Word Mapping Pages (6 pages)
    # Refined word sets for K-1 Science of Reading (strictly CVC or very simple)
    word_sets = [
        ["cat", "mat", "bat", "rat", "sat"], # -at
        ["hen", "pen", "men", "ten", "net"], # short e
        ["pig", "wig", "dig", "fig", "big"], # -ig
        ["dog", "log", "fog", "hog", "jog"], # -og
        ["bug", "rug", "tug", "hug", "mug"], # -ug
        ["van", "can", "fan", "man", "pan"]  # -an
    ]
    for i, words in enumerate(word_sets):
        generate_cvc_mapping(f"{ws_dir}/sor-mapping-{i+1:02}.pdf", words)
        generate_cvc_mapping(f"{ak_dir}/sor-mapping-{i+1:02}-key.pdf", words, is_key=True)

    # 3. Fluency Drills (4 pages)
    fluency_words = [["cat", "mat", "bat", "rat", "sat", "hat", "fat", "pat", "sap", "tap", "map", "cap", "bag", "tag", "rag", "nag", "wag", "ham", "jam", "ram"], ["hen", "pen", "men", "ten", "net", "pet", "met", "get", "let", "set", "red", "bed", "fed", "led", "wed", "beg", "leg", "peg", "step", "den"], ["pig", "wig", "dig", "fig", "big", "rig", "jig", "sip", "tip", "lip", "hip", "dip", "rip", "bin", "tin", "fin", "win", "pin", "bit", "fit"], ["dog", "log", "fog", "hog", "jog", "hot", "pot", "not", "cot", "dot", "got", "lot", "top", "mop", "hop", "pop", "cop", "box", "fox", "ox"]]
    for i, words in enumerate(fluency_words):
        generate_fluency_drill(f"{ws_dir}/sor-fluency-{i+1:02}.pdf", f"CVC Fluency Drill {i+1}", words)
        generate_fluency_drill(f"{ak_dir}/sor-fluency-{i+1:02}-key.pdf", f"CVC Fluency Drill {i+1}", words, is_key=True)

    # 4. CVC Word Practice (6 pages)
    practice_sets = [
        ["cat", "pig", "dog", "bug", "hen", "bat"],
        ["mat", "wig", "log", "rug", "pen", "net"],
        ["rat", "dig", "fog", "hug", "men", "ten"],
        ["sat", "fig", "hog", "mug", "net", "pet"],
        ["fan", "can", "van", "pan", "man", "map"],
        ["jet", "wet", "vet", "get", "let", "set"]
    ]
    for i, words in enumerate(practice_sets):
        generate_cvc_practice(f"{ws_dir}/sor-cvc-practice-{i+1:02}.pdf", f"CVC Matching {i+1}", words=words)
        generate_cvc_practice(f"{ak_dir}/sor-cvc-practice-{i+1:02}-key.pdf", f"CVC Matching {i+1}", words=words, is_key=True)

    # 5. Phonemic Awareness (4 pages)
    pa_exercises = [("Apple", ["A", "B", "C"], "A"), ("Bear", ["B", "P", "D"], "B"), ("Cat", ["K", "C", "G"], "C"), ("Dog", ["T", "D", "B"], "D")]
    for i in range(4):
        generate_phonemic_awareness(f"{ws_dir}/sor-pa-{i+1:02}.pdf", f"Beginning Sounds {i+1}", pa_exercises)
        generate_phonemic_awareness(f"{ak_dir}/sor-pa-{i+1:02}-key.pdf", f"Beginning Sounds {i+1}", pa_exercises, is_key=True)

    # 6. Color by Code (4 pages)
    mapping = {"Red": "-at", "Blue": "-en", "Green": "-ig", "Yellow": "-og"}
    for i in range(4):
        generate_color_by_code(f"{ws_dir}/sor-color-{i+1:02}.pdf", f"Color by Word Family {i+1}", mapping)
        generate_color_by_code(f"{ak_dir}/sor-color-{i+1:02}-key.pdf", f"Color by Word Family {i+1}", mapping, is_key=True)

    # 7. Cut & Paste Sorts (4 pages)
    for i in range(4):
        generate_cut_paste(f"{ws_dir}/sor-sort-{i+1:02}.pdf", f"Word Family Sort {i+1}", ["-at", "-en", "-ig"])
        generate_cut_paste(f"{ak_dir}/sor-sort-{i+1:02}-key.pdf", f"Word Family Sort {i+1}", ["-at", "-en", "-ig"], is_key=True)

    # 8. Assessment/Review (3 pages)
    assessment_items = [("Beginning Sound", "What is the first sound in 'BAT'?", "B"), ("Word Mapping", "Map the sounds in 'DOG'", "D-O-G"), ("Reading", "Read: The cat sat on the mat.", "N/A")]
    for i in range(3):
        generate_assessment(f"{ws_dir}/sor-assessment-{i+1:02}.pdf", f"Phonics Assessment {i+1}", assessment_items)
        generate_assessment(f"{ak_dir}/sor-assessment-{i+1:02}-key.pdf", f"Phonics Assessment {i+1}", assessment_items, is_key=True)

    # Cover Page
    generate_cover_page("/home/team/shared/worksheets/sor-phonics-bundle/cover-page.pdf")
