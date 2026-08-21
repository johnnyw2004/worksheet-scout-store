from PIL import Image, ImageDraw, ImageFont
import os

# Colors
BLUE = (0, 86, 179)
ORANGE = (255, 140, 0)
WHITE = (255, 255, 255)

# Paths
ASSET_DIR = "/home/team/shared/tpt-store-assets"
MASCOT_PATH = "/home/team/shared/branding/scout-mascot.png"
LOGO_PATH = "/home/team/shared/branding/logo.png"
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

os.makedirs(ASSET_DIR, exist_ok=True)

def get_font(size):
    try:
        return ImageFont.truetype(FONT_PATH, size)
    except:
        return ImageFont.load_default()

# 1. Profile Image (500 x 500)
def create_profile_image():
    img = Image.new("RGB", (500, 500), BLUE)
    draw = ImageDraw.Draw(img)
    
    # Add Mascot
    if os.path.exists(MASCOT_PATH):
        mascot = Image.open(MASCOT_PATH).convert("RGBA")
        mascot = mascot.resize((350, 350))
        img.paste(mascot, (75, 50), mascot)
    
    # Add "WS" Text
    font = get_font(60)
    draw.text((250, 420), "WS", fill=WHITE, font=font, anchor="mm")
    
    img.save(os.path.join(ASSET_DIR, "profile-image.png"))

# 2. Main Store Banner (706 x 90)
def create_main_banner():
    img = Image.new("RGB", (706, 90), WHITE)
    draw = ImageDraw.Draw(img)
    
    # Blue background bar
    draw.rectangle([0, 0, 706, 90], fill=BLUE)
    
    # Add Mascot (small)
    if os.path.exists(MASCOT_PATH):
        mascot = Image.open(MASCOT_PATH).convert("RGBA")
        mascot = mascot.resize((80, 80))
        img.paste(mascot, (10, 5), mascot)
    
    # Text
    font_main = get_font(28)
    font_sub = get_font(18)
    draw.text((100, 25), "Worksheet Scout", fill=ORANGE, font=font_main)
    draw.text((100, 55), "Curriculum-Aligned, No-Prep Resources", fill=WHITE, font=font_sub)
    
    img.save(os.path.join(ASSET_DIR, "main-banner.png"))

# 3. Side Banner (160 x 200)
def create_side_banner():
    img = Image.new("RGB", (160, 200), BLUE)
    draw = ImageDraw.Draw(img)
    
    # Add Mascot
    if os.path.exists(MASCOT_PATH):
        mascot = Image.open(MASCOT_PATH).convert("RGBA")
        mascot = mascot.resize((120, 120))
        img.paste(mascot, (20, 10), mascot)
    
    # Text
    font = get_font(20)
    draw.text((80, 160), "Join the", fill=WHITE, font=font, anchor="mm")
    draw.text((80, 185), "Pack!", fill=ORANGE, font=font, anchor="mm")
    
    img.save(os.path.join(ASSET_DIR, "side-banner.png"))

# 4. Leaderboard Banner (984 x 125)
def create_leaderboard_banner():
    img = Image.new("RGB", (984, 125), BLUE)
    draw = ImageDraw.Draw(img)
    
    # Accent bar
    draw.rectangle([0, 115, 984, 125], fill=ORANGE)
    
    # Add Logo if exists, else Mascot
    if os.path.exists(LOGO_PATH):
        logo = Image.open(LOGO_PATH).convert("RGBA")
        logo = logo.resize((100, 100))
        img.paste(logo, (50, 12), logo)
    
    # Add Mascot at the end
    if os.path.exists(MASCOT_PATH):
        mascot = Image.open(MASCOT_PATH).convert("RGBA")
        mascot = mascot.resize((110, 110))
        img.paste(mascot, (850, 7), mascot)
    
    # Text
    font_main = get_font(48)
    font_sub = get_font(24)
    draw.text((180, 20), "Worksheet Scout", fill=WHITE, font=font_main)
    draw.text((180, 75), "Professional Grade Resources for K-2", fill=ORANGE, font=font_sub)
    
    img.save(os.path.join(ASSET_DIR, "leaderboard-banner.png"))

if __name__ == "__main__":
    create_profile_image()
    create_main_banner()
    create_side_banner()
    create_leaderboard_banner()
    print("Store assets generated in /home/team/shared/tpt-store-assets/")
