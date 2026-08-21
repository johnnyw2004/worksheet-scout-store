import os
from worksheet_utils import get_clipart_path
from fpdf import FPDF
import random

# Constants
BLUE = (0, 86, 179)
ORANGE = (255, 140, 0)
DARK_GRAY = (52, 58, 64)
LIGHT_GRAY = (108, 117, 125)

DOLCH_PRE_PRIMER = ["a", "and", "away", "big", "blue", "can", "come", "down", "find", "for", "funny", "go", "help", "here", "I", "in", "is", "it", "jump", "little", "look", "make", "me", "my", "not", "one", "play", "red", "run", "said", "see", "the", "three", "to", "two", "up", "we", "where", "yellow", "you"]
DOLCH_PRIMER_10 = ["all", "am", "are", "at", "ate", "be", "black", "brown", "but", "came"]
SIGHT_WORDS = DOLCH_PRE_PRIMER + DOLCH_PRIMER_10

class WorksheetPDF(FPDF):
    def __init__(self, title, grade, instructions):
        super().__init__(orientation='P', unit='mm', format='Letter')
        self.ws_title = title
        self.grade = grade
        self.instructions = instructions
        self.is_answer_key = False

    def header(self):
        # Letter size is 215.9 x 279.4 mm
        # Border - Adjusted for Letter size
        self.set_draw_color(*BLUE)
        self.set_line_width(1)
        self.rect(5, 5, 205.9, 269.4)
        
        # Branding Header
        self.set_font("helvetica", "B", 10)
        self.set_text_color(*BLUE)
        mascot_path = "/home/team/shared/branding/scout-mascot.png"
        
        # Scout Mascot - Fixed position
        if os.path.exists(mascot_path): self.image(mascot_path, 185, 10, 10)
        
        self.set_xy(10, 8)
        self.cell(0, 5, "Worksheet Scout | Sight Word Superstars", align="L")
        
        if self.is_answer_key:
            self.set_font("helvetica", "B", 14)
            self.set_text_color(*ORANGE)
            self.set_xy(150, 12)
            self.cell(30, 10, "ANSWER KEY", align="R")

        # Title and Grade
        self.set_y(15)
        self.set_font("helvetica", "B", 20)
        self.set_text_color(*BLUE)
        self.cell(0, 10, self.ws_title.upper(), align="C", new_x="LMARGIN", new_y="NEXT")
        
        self.set_font("helvetica", "I", 10)
        self.set_text_color(*DARK_GRAY)
        self.cell(0, 5, f"Grade: {self.grade} | Name: __________________________", align="C", new_x="LMARGIN", new_y="NEXT")
        
        # Instructions Box
        self.ln(5)
        self.set_fill_color(240, 240, 240)
        self.set_font("helvetica", "B", 11)
        self.cell(0, 8, f"  INSTRUCTIONS: {self.instructions}", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.set_text_color(*LIGHT_GRAY)
        self.cell(0, 10, f"© Worksheet Scout - Sight Word Superstars Mega Bundle - Page {self.page_no()}", align="C")

def generate_mapping_page(output_path, title, words, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Say the word, tap the sounds, map it in boxes, and write it.")
    pdf.is_answer_key = is_key
    pdf.add_page()
    
    y_start = 65
    for i, word in enumerate(words):
        row_y = y_start + (i * 32)
        pdf.set_xy(15, row_y)
        # Word
        pdf.set_font("helvetica", "B", 24)
        pdf.set_text_color(*DARK_GRAY)
        pdf.cell(45, 20, word.upper(), border=0)
        
        # Tap/Map/Write Labels
        pdf.set_font("helvetica", "B", 7)
        pdf.set_text_color(*LIGHT_GRAY)
        pdf.text(65, row_y + 4, "TAP")
        pdf.text(105, row_y + 4, "MAP")
        pdf.text(165, row_y + 4, "WRITE")
        
        # Tapping circles
        for j in range(len(word)):
            pdf.ellipse(65 + (j*10), row_y + 6, 8, 8)
            
        # Mapping boxes - dynamic based on word length
        pdf.set_draw_color(*DARK_GRAY)
        box_size = 11
        for j in range(len(word)):
            pdf.rect(105 + (j*(box_size+1)), row_y + 5, box_size, box_size)
            if is_key:
                pdf.set_font("helvetica", "B", 10)
                pdf.set_text_color(*ORANGE)
                # Center text in box
                pdf.set_xy(105 + (j*(box_size+1)), row_y + 5)
                pdf.cell(box_size, box_size, word[j].upper(), align="C")
        
        # Writing line
        pdf.line(160, row_y + 16, 195, row_y + 16)
        if is_key:
            pdf.set_font("helvetica", "B", 14)
            pdf.set_text_color(*ORANGE)
            pdf.set_xy(160, row_y + 4)
            pdf.cell(35, 12, word.upper(), align="C")
            
    pdf.output(output_path)

def generate_color_mystery_page(output_path, title, word_mapping, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Color the squares by the sight word code to reveal a mystery picture.")
    pdf.is_answer_key = is_key
    pdf.add_page()
    
    # Legend at the TOP to avoid overlap
    pdf.set_xy(15, 55)
    pdf.set_font("helvetica", "B", 12)
    pdf.set_text_color(*BLUE)
    pdf.cell(0, 10, "COLOR CODE:", new_x="LMARGIN", new_y="NEXT")
    
    pdf.set_font("helvetica", "B", 11)
    pdf.set_text_color(*DARK_GRAY)
    codes = list(word_mapping.items())
    
    # Display codes in a row
    for word, color in codes:
        pdf.set_fill_color(255, 255, 255)
        pdf.rect(pdf.get_x(), pdf.get_y(), 5, 5, "D")
        pdf.set_x(pdf.get_x() + 7)
        pdf.cell(35, 5, f"{word.upper()} = {color}")
    
    # Grid
    grid_rows = 10
    grid_cols = 10
    grid_size = 15 # Large enough for readability
    
    # Center the grid
    x_off = (210 - (grid_cols * grid_size)) / 2
    y_off = 85
    
    words = list(word_mapping.keys())
    for row in range(grid_rows):
        for col in range(grid_cols):
            word = random.choice(words)
            pdf.set_draw_color(*LIGHT_GRAY)
            current_x = x_off + (col * grid_size)
            current_y = y_off + (row * grid_size)
            
            if is_key:
                color_str = word_mapping[word].lower()
                c_map = {"red": (255, 0, 0), "blue": (0, 0, 255), "green": (0, 255, 0), "yellow": (255, 255, 0), "orange": (255, 165, 0), "pink": (255, 192, 203)}
                pdf.set_fill_color(*c_map.get(color_str, (200, 200, 200)))
                pdf.rect(current_x, current_y, grid_size, grid_size, "DF")
            else:
                pdf.rect(current_x, current_y, grid_size, grid_size)
                pdf.set_font("helvetica", "B", 10) # Larger font
                pdf.set_text_color(*LIGHT_GRAY)
                pdf.set_xy(current_x, current_y)
                pdf.cell(grid_size, grid_size, word.upper(), border=0, align="C")
                
    pdf.output(output_path)

def generate_trace_write_page(output_path, title, words, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Trace the sight word and then write it on your own.")
    pdf.is_answer_key = is_key
    pdf.add_page()
    for i, word in enumerate(words):
        row_y = 60 + (i * 22)
        pdf.set_xy(15, row_y)
        pdf.set_font("helvetica", "B", 16)
        pdf.set_text_color(*DARK_GRAY)
        pdf.cell(30, 15, word, align="L")
        
        # Trace box
        pdf.set_draw_color(*LIGHT_GRAY)
        pdf.set_font("helvetica", "", 24)
        pdf.set_text_color(220, 220, 220)
        pdf.cell(60, 15, word, border=1, align="C")
        
        # Write box
        pdf.set_text_color(*DARK_GRAY)
        pdf.cell(80, 15, "", border=1)
        
        if is_key:
            pdf.set_font("helvetica", "B", 18)
            pdf.set_text_color(*ORANGE)
            pdf.text(125, row_y + 10, word)
    pdf.output(output_path)

def generate_cut_paste_sentence(output_path, title, sentence_data, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Read the sentence. Cut out the words at the bottom and glue them in the correct spot.")
    pdf.is_answer_key = is_key
    pdf.add_page()
    for i, (sentence, correct_word) in enumerate(sentence_data):
        y = 60 + (i * 35)
        pdf.set_xy(15, y)
        pdf.set_font("helvetica", "B", 18)
        pdf.set_text_color(*DARK_GRAY)
        display_sentence = sentence.replace("____", "________")
        pdf.cell(0, 15, f"{i+1}. {display_sentence}")
        if is_key:
            pdf.set_text_color(*ORANGE)
            pdf.text(80, y + 10, correct_word)
    # Cut area
    pdf.set_draw_color(*LIGHT_GRAY); pdf.line(10, 230, 200, 230); pdf.text(10, 235, "Cut these words and glue above:")
    words_to_cut = [d[1] for d in sentence_data]; random.shuffle(words_to_cut)
    for i, word in enumerate(words_to_cut):
        pdf.rect(20 + (i*35), 245, 30, 15); pdf.set_font("helvetica", "B", 14); pdf.set_text_color(*DARK_GRAY); pdf.set_xy(20 + (i*35), 245); pdf.cell(30, 15, word, align="C")
    pdf.output(output_path)

def generate_word_hunt(output_path, title, target_words, is_key=False):
    pdf = WorksheetPDF(title, "K-1", f"Find and color the target words: {', '.join(target_words)}")
    pdf.is_answer_key = is_key; pdf.add_page()
    all_words = SIGHT_WORDS.copy(); grid = []
    for _ in range(8):
        row = []
        for _ in range(5):
            row.append(random.choice(target_words) if random.random() < 0.3 else random.choice(all_words))
        grid.append(row)
    y_off = 60
    for r, row in enumerate(grid):
        for c, word in enumerate(row):
            pdf.set_draw_color(*LIGHT_GRAY)
            if is_key and word in target_words:
                pdf.set_fill_color(*ORANGE); pdf.rect(20 + (c*35), y_off + (r*22), 30, 15, "F"); pdf.set_text_color(255, 255, 255)
            else:
                pdf.rect(20 + (c*35), y_off + (r*22), 30, 15); pdf.set_text_color(*DARK_GRAY)
            pdf.set_font("helvetica", "B", 12); pdf.set_xy(20 + (c*35), y_off + (r*22)); pdf.cell(30, 15, word, align="C")
    pdf.output(output_path)

def generate_read_trace_build(output_path, title, word, is_key=False):
    pdf = WorksheetPDF(title, "K-1", f"Practice the word: {word}")
    pdf.is_answer_key = is_key; pdf.add_page()
    pdf.set_font("helvetica", "B", 16); pdf.set_text_color(*BLUE); pdf.text(20, 60, "1. READ IT")
    pdf.set_font("helvetica", "B", 40); pdf.set_text_color(*DARK_GRAY); pdf.text(50, 80, word)
    pdf.set_font("helvetica", "B", 16); pdf.set_text_color(*BLUE); pdf.text(20, 110, "2. TRACE IT")
    pdf.set_font("helvetica", "B", 40); pdf.set_text_color(230, 230, 230); pdf.text(50, 130, word)
    pdf.set_font("helvetica", "B", 16); pdf.set_text_color(*BLUE); pdf.text(20, 160, "3. WRITE IT")
    pdf.line(50, 185, 160, 185)
    if is_key: pdf.set_font("helvetica", "B", 30); pdf.set_text_color(*ORANGE); pdf.text(55, 180, word)
    pdf.set_font("helvetica", "B", 16); pdf.set_text_color(*BLUE); pdf.text(20, 210, "4. BUILD IT (Cut and Glue Letters)")
    letters = list(word); random.shuffle(letters); pdf.set_draw_color(*LIGHT_GRAY)
    for i, char in enumerate(letters):
        pdf.rect(20 + (i*20), 240, 15, 15); pdf.set_xy(20 + (i*20), 240); pdf.set_font("helvetica", "B", 12); pdf.set_text_color(*DARK_GRAY); pdf.cell(15, 15, char, align="C")
    pdf.output(output_path)

def generate_fluency_page(output_path, title, words, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Read the words as fast as you can. Color a star for each time you finish the page!")
    pdf.is_answer_key = is_key; pdf.add_page(); y_off = 65
    for r in range(5):
        row_words = random.sample(words, 5); pdf.set_xy(15, y_off + (r * 30)); pdf.set_font("helvetica", "B", 20); pdf.set_text_color(*DARK_GRAY); pdf.cell(0, 20, "    ".join(row_words), align="C")
    pdf.set_xy(15, 240); pdf.set_font("helvetica", "B", 12); pdf.set_text_color(*BLUE); pdf.cell(0, 10, "MY FLUENCY SCORE:")
    for i in range(3):
        pdf.ellipse(100 + (i*15), 242, 10, 10)
        if is_key: pdf.set_fill_color(*ORANGE); pdf.ellipse(100 + (i*15), 242, 10, 10, "F")
    pdf.output(output_path)

def generate_assessment_page(output_path, title, tasks, is_key=False):
    pdf = WorksheetPDF(title, "K-1", "Show what you know about sight words!")
    pdf.is_answer_key = is_key; pdf.add_page()
    for i, (q, ans) in enumerate(tasks):
        y = 60 + (i * 45); pdf.set_font("helvetica", "B", 14); pdf.set_text_color(*BLUE); pdf.text(20, y, f"{i+1}. {q}"); pdf.set_draw_color(*LIGHT_GRAY); pdf.rect(20, y + 5, 170, 25)
        if is_key: pdf.set_font("helvetica", "B", 16); pdf.set_text_color(*ORANGE); pdf.text(25, y + 20, ans)
    pdf.output(output_path)

def generate_cover_page(output_path):
    pdf = FPDF(orientation='P', unit='mm', format='Letter'); pdf.add_page(); pdf.set_draw_color(*BLUE); pdf.set_line_width(2); pdf.rect(5, 5, 205.9, 269.4)
    pdf.set_y(50); pdf.set_font("helvetica", "B", 40); pdf.set_text_color(*BLUE); pdf.cell(0, 20, "SIGHT WORD", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("helvetica", "B", 60); pdf.set_text_color(*ORANGE); pdf.cell(0, 30, "SUPERSTARS", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_y(120); pdf.set_font("helvetica", "B", 24); pdf.set_text_color(*DARK_GRAY); pdf.cell(0, 20, "MEGA BUNDLE", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("helvetica", "I", 18); pdf.cell(0, 15, "50 Essential Dolch Sight Words", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_y(180); pdf.set_font("helvetica", "B", 16); pdf.set_text_color(*BLUE); pdf.multi_cell(0, 10, "Mapping | Tracing | Mystery Pictures\nSentence Building | Word Hunts | Fluency", align="C")
    pdf.set_y(250); pdf.set_font("helvetica", "B", 14); pdf.set_text_color(*DARK_GRAY); pdf.cell(0, 10, "Created by Worksheet Scout", align="C")
    pdf.output(output_path)

if __name__ == "__main__":
    ws_dir = "/home/team/shared/worksheets/sight-words-bundle/worksheets"; ak_dir = "/home/team/shared/worksheets/sight-words-bundle/answer-keys"
    os.makedirs(ws_dir, exist_ok=True); os.makedirs(ak_dir, exist_ok=True)
    for i in range(8):
        words = SIGHT_WORDS[i*6:i*6+6]
        generate_mapping_page(f"{ws_dir}/sight-word-mapping-{i+1:02}.pdf", f"Sight Word Mapping {i+1}", words)
        generate_mapping_page(f"{ak_dir}/sight-word-mapping-{i+1:02}-key.pdf", f"Sight Word Mapping {i+1}", words, is_key=True)
    for i in range(6):
        words = SIGHT_WORDS[i*8:i*8+8]
        generate_trace_write_page(f"{ws_dir}/trace-write-{i+1:02}.pdf", f"Trace & Write {i+1}", words)
        generate_trace_write_page(f"{ak_dir}/trace-write-{i+1:02}-key.pdf", f"Trace & Write {i+1}", words, is_key=True)
    color_sets = [{"the": "Red", "and": "Blue", "a": "Green", "to": "Yellow"}, {"in": "Orange", "is": "Pink", "you": "Blue", "that": "Green"}, {"it": "Red", "he": "Yellow", "was": "Blue", "for": "Pink"}, {"on": "Green", "are": "Orange", "as": "Red", "with": "Blue"}, {"his": "Yellow", "they": "Pink", "I": "Green", "at": "Orange"}]
    for i, mapping in enumerate(color_sets):
        generate_color_mystery_page(f"{ws_dir}/mystery-picture-{i+1:02}.pdf", f"Mystery Picture {i+1}", mapping)
        generate_color_mystery_page(f"{ak_dir}/mystery-picture-{i+1:02}-key.pdf", f"Mystery Picture {i+1}", mapping, is_key=True)
    sentences = [[("I see ____ big cat.", "the"), ("Can you ____ me?", "help")], [("____ is a red bird.", "Here"), ("We like to ____.", "play")], [("Look at ____ little pig.", "the"), ("It ____ a funny dog.", "is")], [("I can ____ the ball.", "find"), ("____ you see me?", "Can")], [("Away we ____!", "go"), ("One, ____, three!", "two")]]
    for i, s_data in enumerate(sentences):
        generate_cut_paste_sentence(f"{ws_dir}/sentence-build-{i+1:02}.pdf", f"Sentence Builder {i+1}", s_data)
        generate_cut_paste_sentence(f"{ak_dir}/sentence-build-{i+1:02}-key.pdf", f"Sentence Builder {i+1}", s_data, is_key=True)
    hunt_sets = [["the", "and", "a", "to"], ["in", "is", "you", "it"], ["for", "on", "are", "as"], ["with", "his", "they", "I"]]
    for i, targets in enumerate(hunt_sets):
        generate_word_hunt(f"{ws_dir}/word-hunt-{i+1:02}.pdf", f"Word Hunt {i+1}", targets)
        generate_word_hunt(f"{ak_dir}/word-hunt-{i+1:02}-key.pdf", f"Word Hunt {i+1}", targets, is_key=True)
    for i in range(5):
        word = SIGHT_WORDS[i]
        generate_read_trace_build(f"{ws_dir}/practice-word-{i+1:02}.pdf", f"Word Superstar: {word}", word)
        generate_read_trace_build(f"{ak_dir}/practice-word-{i+1:02}-key.pdf", f"Word Superstar: {word}", word, is_key=True)
    for i in range(4):
        words = SIGHT_WORDS[i*10:(i+1)*10]
        generate_fluency_page(f"{ws_dir}/fluency-{i+1:02}.pdf", f"Sight Word Fluency {i+1}", words)
        generate_fluency_page(f"{ak_dir}/fluency-{i+1:02}-key.pdf", f"Sight Word Fluency {i+1}", words, is_key=True)
    assessments = [[("Write the word 'THE'", "the"), ("Circle the word: AND / ANT", "AND"), ("Fill in: I ____ a cat.", "see")], [("Write the word 'YOU'", "you"), ("Circle the word: FOR / FRO", "FOR"), ("Fill in: It is ____.", "big")], [("Write the word 'SAID'", "said"), ("Circle the word: WHERE / WERE", "WHERE"), ("Fill in: Look at ____.", "me")]]
    for i, tasks in enumerate(assessments):
        generate_assessment_page(f"{ws_dir}/assessment-{i+1:02}.pdf", f"Assessment {i+1}", tasks)
        generate_assessment_page(f"{ak_dir}/assessment-{i+1:02}-key.pdf", f"Assessment {i+1}", tasks, is_key=True)
    generate_cover_page("/home/team/shared/worksheets/sight-words-bundle/cover-page.pdf")
    print("Sight Word Bundle Generated Successfully!")
