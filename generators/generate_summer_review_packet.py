import os
from fpdf import FPDF
import random

# Constants
BLUE = (0, 86, 179)
ORANGE = (255, 140, 0)
DARK_GRAY = (52, 58, 64)
LIGHT_GRAY = (108, 117, 125)

from worksheet_utils import get_clipart_path

class SummerWorksheetPDF(FPDF):
    def __init__(self, title, instructions=""):
        # Explicitly use Letter size
        super().__init__(orientation='P', unit='mm', format='Letter')
        self.ws_title = title
        self.instructions = instructions
        self.is_answer_key = False
        self.set_auto_page_break(auto=True, margin=15)

    def header(self):
        # Letter size is 215.9 x 279.4 mm
        # Border - Adjusted for Letter size
        self.set_draw_color(*BLUE)
        self.set_line_width(0.5)
        self.rect(5, 5, 205.9, 269.4)
        
        # Header Branding
        self.set_font("helvetica", "B", 8)
        self.set_text_color(*BLUE)
        self.set_xy(10, 8)
        self.cell(0, 5, "Worksheet Scout | Ultimate Summer Review Packet", align="L")
        
        if self.is_answer_key:
            self.set_font("helvetica", "B", 14)
            self.set_text_color(*ORANGE)
            self.set_xy(160, 10) # Adjusted for Letter width
            self.cell(40, 10, "ANSWER KEY", align="R")
            self.set_text_color(*BLUE)

        # Scout Mascot - Fixed position
        mascot_path = "/home/team/shared/branding/scout-mascot.png"
        if os.path.exists(mascot_path):
            self.image(mascot_path, 185, 12, 12) # Adjusted for Letter
        
        # Title
        self.set_y(18)
        self.set_font("helvetica", "B", 18)
        self.set_text_color(*BLUE)
        self.cell(0, 10, self.ws_title.upper(), align="C", new_x="LMARGIN", new_y="NEXT")
        
        self.set_font("helvetica", "I", 10)
        self.set_text_color(*DARK_GRAY)
        self.cell(0, 5, "Name: _____________________________________", align="C", new_x="LMARGIN", new_y="NEXT")
        
        if self.instructions:
            self.ln(3)
            self.set_fill_color(245, 245, 245)
            self.set_font("helvetica", "B", 10)
            self.set_x(10)
            self.cell(195.9, 8, f"  Instructions: {self.instructions}", fill=True, new_x="LMARGIN", new_y="NEXT")
            self.ln(2)

    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.set_text_color(*LIGHT_GRAY)
        self.cell(0, 10, f"© Worksheet Scout - Summer Review - Page {self.page_no()}", align="C")

    def add_summer_decorations(self):
        # Add summer icons for visual appeal
        icons = ["sun", "beachball", "star", "flower"]
        for _ in range(3):
            icon = random.choice(icons)
            path = get_clipart_path(icon)
            if path:
                x = random.choice([10, 185])
                y = random.randint(50, 250)
                self.image(path, x, y, 10, 10)

# --- Activity Generation Functions ---

def add_phonics_page(pdf):
    words = ["cat", "dog", "pig", "sun", "bat", "map"]
    pdf.instructions = "Look at the picture and write the missing sounds."
    pdf.add_page()
    pdf.add_summer_decorations()
    for i, word in enumerate(words):
        y = 65 + (i * 32)
        pdf.set_draw_color(*LIGHT_GRAY)
        pdf.rect(20, y, 25, 25) # Picture box
        clip_path = get_clipart_path(word)
        if clip_path:
            pdf.image(clip_path, 21, y+1, 23, 23)
        
        # Letter boxes
        pdf.set_text_color(*DARK_GRAY)
        for j, char in enumerate(word):
            pdf.rect(60 + (j*15), y + 5, 12, 12)
            if pdf.is_answer_key:
                pdf.set_font("helvetica", "B", 10)
                pdf.set_text_color(*ORANGE)
                pdf.set_xy(60 + (j*15), y + 5)
                pdf.cell(12, 12, char.upper(), align="C")
                pdf.set_text_color(*DARK_GRAY)
    
def add_math_addition_page(pdf):
    pdf.instructions = "Solve the addition problems below."
    pdf.add_page()
    pdf.add_summer_decorations()
    for row in range(6):
        for col in range(2):
            x = 35 + (col*80)
            y = 70 + (row*30)
            pdf.set_font("helvetica", "B", 18)
            pdf.set_text_color(*DARK_GRAY)
            a, b = random.randint(1, 10), random.randint(1, 10)
            pdf.set_xy(x, y)
            pdf.cell(40, 10, f"{a} + {b} = _______", align="L")
            if pdf.is_answer_key:
                pdf.set_text_color(*ORANGE)
                pdf.set_xy(x + 25, y)
                pdf.cell(15, 10, str(a+b), align="C")
                pdf.set_text_color(*DARK_GRAY)

def add_writing_prompt(pdf, prompt):
    pdf.instructions = "Draw a picture and write about the prompt."
    pdf.add_page()
    pdf.add_summer_decorations()
    pdf.set_font("helvetica", "B", 14)
    pdf.set_text_color(*DARK_GRAY)
    pdf.set_xy(15, 60)
    pdf.multi_cell(180, 10, f"PROMPT: {prompt}")
    
    pdf.set_draw_color(*LIGHT_GRAY)
    pdf.rect(15, 85, 180, 70) # Drawing box
    pdf.set_font("helvetica", "I", 10)
    pdf.set_xy(15, 85)
    pdf.cell(180, 70, "(Draw Your Picture Here)", align="C")
    
    # Writing lines
    for i in range(5):
        y = 170 + (i * 15)
        pdf.line(15, y, 195, y)

def generate_full_packet(is_key=False):
    pdf = SummerWorksheetPDF("Summer Review Packet", "Entering 1st Grade")
    pdf.is_answer_key = is_key
    
    # Reading Log
    pdf.ws_title = "Summer Reading Log"
    pdf.instructions = "Color a book for every book you read!"
    pdf.add_page()
    pdf.add_summer_decorations()
    
    # Visual Reading Log
    book_path = get_clipart_path("pencil") # Using pencil or similar if no book
    for r in range(5):
        for c in range(10):
            x, y = 20 + (c*17), 70 + (r*35)
            pdf.rect(x, y, 12, 15) # Simple book shape
            pdf.set_font("helvetica", "", 6)
            pdf.set_xy(x, y+16)
            pdf.cell(12, 5, "Title", align="C")

    # Math Tracker
    pdf.ws_title = "Math Progress Tracker"
    pdf.instructions = "Color a star for every 10 minutes of math practice."
    pdf.add_page()
    pdf.add_summer_decorations()
    star_path = get_clipart_path("star")
    for i in range(50):
        row = i // 10
        col = i % 10
        x, y = 20 + (col*17), 80 + (row*25)
        if star_path:
            pdf.image(star_path, x, y, 12, 12)
        else:
            pdf.ellipse(x, y, 10, 10)

    # Main Content
    sections = [
        ("Phonics Fun", add_phonics_page, 10),
        ("Math Master", add_math_addition_page, 10),
        ("Summer Writing", add_writing_prompt, 5),
    ]
    
    prompts = ["My favorite summer treat is...", "At the beach, I like to...", "One thing I want to learn this summer is...", "The best park in town has...", "I like to play outside because..."]

    for title, func, count in sections:
        pdf.ws_title = title
        for i in range(count):
            if func == add_writing_prompt:
                func(pdf, random.choice(prompts))
            else:
                func(pdf)
                
    return pdf

if __name__ == "__main__":
    output_dir = "/home/team/shared/worksheets/summer-review-packet"
    os.makedirs(output_dir, exist_ok=True)
    
    # Use fixed seed for consistency between WS and AK
    random.seed(42)
    print("Generating Summer Review Packet...")
    packet = generate_full_packet(is_key=False)
    packet.output(f"{output_dir}/ultimate-summer-review-k-1.pdf")
    
    random.seed(42)
    print("Generating Answer Key...")
    key = generate_full_packet(is_key=True)
    key.output(f"{output_dir}/ultimate-summer-review-k-1-key.pdf")
    
    print("Done!")
