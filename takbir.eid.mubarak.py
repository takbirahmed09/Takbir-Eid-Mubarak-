import time
import sys
import os
import random
import math
import shutil

# টার্মিনালের সাইজ নেওয়া
try:
    cols, lines = shutil.get_terminal_size()
except:
    cols, lines = 60, 30

center_x = cols // 2
center_y = lines // 2

# কালার কোড (Neon/Cyberpunk Vibe)
class C:
    RESET = '\033[0m'
    GREEN = '\033[38;5;46m'       # Neon Green
    CYAN = '\033[38;5;51m'        # Bright Cyan
    YELLOW = '\033[38;5;226m'     # Bright Yellow
    RED = '\033[38;5;196m'        # Bright Red
    MAGENTA = '\033[38;5;201m'    # Neon Pink/Magenta
    WHITE = '\033[38;5;231m'
    GRAY = '\033[38;5;240m'

def move(y, x):
    sys.stdout.write(f"\033[{int(y)};{int(x)}H")

def clear():
    sys.stdout.write("\033[2J\033[H")

def setup():
    sys.stdout.write("\033[?25l") # হাইড কার্সর
    clear()

def restore():
    sys.stdout.write(C.RESET + "\033[?25h\033[2J\033[H")

setup()

try:
    # --- ফেজ ১: অ্যানিমেশন ---
    plant_chars = ['|', '║', '░', '▒', '▓']
    for i in range(lines - 2, lines // 2 + 5, -1):
        move(i, center_x)
        sys.stdout.write(C.GREEN + random.choice(plant_chars))
        
        # পাতা বা স্পার্ক
        if i % 3 == 0:
            move(i, center_x - 2)
            sys.stdout.write(C.CYAN + "\\")
            move(i, center_x + 2)
            sys.stdout.write(C.CYAN + "/")
            
        sys.stdout.flush()
        time.sleep(0.08)
    
    time.sleep(0.5)

    # --- ফেজ ২: রকেট লঞ্চ ---
    rocket_art = [
        "   /\\   ",
        "  (  )  ",
        "  (  )  ",
        " /|/\\|\\ ",
        " /_||_\\ "
    ]
    
    # রকেট উপরে ওঠা
    for y in range(lines // 2 + 5, 2, -1):
        clear()
        
        # রকেট প্রিন্ট
        for r_y, row in enumerate(rocket_art):
            if y + r_y < lines:
                move(y + r_y, center_x - 4)
                sys.stdout.write(C.WHITE + row)
                
        # আগুন ও ধোঁয়া
        move(y + len(rocket_art), center_x - 2)
        sys.stdout.write(random.choice([C.RED + " ) ( ", C.YELLOW + " ( ) ", C.MAGENTA + " )*("]))
        
        move(y + len(rocket_art) + 1, center_x - 3)
        sys.stdout.write(C.GRAY + "  . .  ")
        
        sys.stdout.flush()
        time.sleep(0.05)

    # --- ফেজ ৩: গ্র্যান্ড এক্সপ্লোশন (Particle Physics) ---
    particles = []
    for _ in range(60): # ৬০টি কণা
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(0.5, 2.5)
        particles.append({
            'x': center_x, 
            'y': 5, 
            'vx': math.cos(angle) * speed * 2, # x অক্ষের প্রসারণ বেশি (টার্মিনালের জন্য)
            'vy': math.sin(angle) * speed,
            'life': random.randint(10, 25),
            'color': random.choice([C.RED, C.YELLOW, C.CYAN, C.MAGENTA, C.GREEN])
        })

    for frame in range(25):
        clear()
        for p in particles:
            if p['life'] > 0:
                p['x'] += p['vx']
                p['y'] += p['vy']
                p['vy'] += 0.1 # গ্র্যাভিটি
                p['life'] -= 1
                
                if 0 < p['y'] < lines and 0 < p['x'] < cols:
                    move(p['y'], p['x'])
                    sys.stdout.write(p['color'] + random.choice(['*', '•', '°', '✨', 'x']))
        sys.stdout.flush()
        time.sleep(0.05)

    # --- ফেজ ৪: EID MUBARAK (স্মার্ট প্লেসমেন্ট) ---
    clear()
    eid_text = [
        "███████╗██╗██████╗ ",
        "██╔════╝██║██╔══██╗",
        "█████╗  ██║██║  ██║",
        "██╔══╝  ██║██║  ██║",
        "███████╗██║██████╔╝",
        "╚══════╝╚═╝╚═════╝ "
    ]
    mubarak_text = [
        "███╗   ███╗██╗   ██╗██████╗  █████╗ ██████╗  █████╗ ██╗  ██╗",
        "████╗ ████║██║   ██║██╔══██╗██╔══██╗██╔══██╗██╔══██╗██║ ██╔╝",
        "██╔████╔██║██║   ██║██████╔╝███████║██████╔╝███████║█████╔╝ ",
        "██║╚██╔╝██║██║   ██║██╔══██╗██╔══██║██╔══██╗██╔══██║██╔═██╗ ",
        "██║ ╚═╝ ██║╚██████╔╝██████╔╝██║  ██║██║  ██║██║  ██║██║  ██╗",
        "╚═╝     ╚═╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝"
    ]

    # লেখাগুলো ব্লিংক করানো
    colors = [C.CYAN, C.GREEN, C.YELLOW, C.MAGENTA]
    for _ in range(5):
        c_color = random.choice(colors)
        
        # EID প্রিন্ট
        for i, line in enumerate(eid_text):
            move(lines//2 - 8 + i, max(1, center_x - len(line)//2))
            sys.stdout.write(c_color + line)
            
        # MUBARAK প্রিন্ট (মোবাইলের স্ক্রিন ছোট হলে এলাইনমেন্ট ঠিক রাখবে)
        for i, line in enumerate(mubarak_text):
            move(lines//2 - 1 + i, max(1, center_x - len(line)//2))
            sys.stdout.write(C.WHITE + line)
            
        sys.stdout.flush()
        time.sleep(0.3)

    # --- ফেজ ৫: সিগনেচার (Made by Takbir🫶) ---
    sig_text = "Made by Takbir 🫶"
    move(lines//2 + 7, center_x - len(sig_text)//2)
    
    # টাইপিং ইফেক্ট
    for char in sig_text:
        if char == '🫶':
            sys.stdout.write(char)
        else:
            sys.stdout.write(C.GREEN + char)
        sys.stdout.flush()
        time.sleep(0.1)

    # সবশেষে স্টার বা স্পার্কল
    for _ in range(15):
        move(random.randint(1, lines), random.randint(1, cols))
        sys.stdout.write(random.choice([C.YELLOW, C.CYAN]) + "✨")
        sys.stdout.flush()
        time.sleep(0.1)

    move(lines, 1)
    sys.stdout.write(C.RESET)

except KeyboardInterrupt:
    restore()
    print("\nঅ্যানিমেশন বন্ধ করা হয়েছে।")
