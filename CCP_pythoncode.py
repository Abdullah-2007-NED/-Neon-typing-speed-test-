import tkinter as tk                
from tkinter import ttk             
import time
import random
import winsound

# -------------------- COLORS (Neon Theme) --------------------
BG_COLOR = "#05060A"
FRAME_COLOR = "#111827"
TEXT_BG = "#1F2937"
TEXT_FG = "#F3F4F6"

NEON_BLUE = "#00EEFF"
NEON_PURPLE = "#A855F7"
NEON_GREEN = "#4ADE80"
NEON_RED = "#FB7185"

# -------------------- SENTENCES --------------------
basic_sentences = [
    "Practice makes perfect.",
    "Coding improves problem solving.",
    "Typing fast needs practice.",
    "Python is easy and powerful.",
    "An apple a day keep the doctor away."
]

medium_sentences = [
    "Programming becomes easier with consistency and patience.",
    "Typing accuracy increases when you avoid looking at the keyboard.",
    "Creativity grows when you experiment with different coding ideas.",
    "Proper posture and hand hand alignment are critical for long term comfort.",
    "Self care is an important thing which we usually ignore."
]

hard_sentences = [
    "Mastering algorithms requires deep understanding, persistence, and continuous practice.",
    "High typing speed is achieved through rhythm, focus, and consistent daily training.",
    "Debugging complex code demands patience, attention to detail, and logical reasoning.",
    "Just staying one day ahead of yesterday is true win for an individual.",
    "While I was studying for my exam, my friends were watching a movie."
]

# -------------------- GLOBALS --------------------
start_time = 0
timer_running = False
elapsed_time = 0
current_sentence = ""
current_level = "Basic"

# -------------------- FUNCTIONS --------------------
def play_sound(type):
    if type == "click":                                 #sound keliye
        winsound.Beep(1200, 70)
    elif type == "success":
        winsound.Beep(1500, 120)
    elif type == "error":
        winsound.Beep(600, 150)

# Levenshtein Edit Distance Algorithm
def edit_distance(s1, s2):
    len1, len2 = len(s1), len(s2)
    dp = [[0]*(len2+1) for _ in range(len1+1)]
    for i in range(len1+1):
        dp[i][0] = i
    for j in range(len2+1):
        dp[0][j] = j
    for i in range(1,len1+1):
        for j in range(1,len2+1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j-1], dp[i-1][j], dp[i][j-1])
    return dp[len1][len2]

def set_level(level):
    global current_level
    current_level = level
    play_sound("click")
    generate_sentence()

def generate_sentence():
    global current_sentence, start_time, elapsed_time, timer_running
    timer_running = False
    elapsed_time = 0
    timer_label.config(text="Time: 0.00 sec")
    
    if current_level == "Basic":
        current_sentence = random.choice(basic_sentences)
    elif current_level == "Medium":
        current_sentence = random.choice(medium_sentences)
    else:
        current_sentence = random.choice(hard_sentences)
    
    sentence_box.config(state="normal")
    sentence_box.delete(1.0,"end")
    sentence_box.insert("end", current_sentence)
    sentence_box.config(state="disabled")

    typing_box.delete(1.0,"end")
    typing_box.config(state="disabled")

    result_box.config(state="normal")
    result_box.delete(1.0,"end")
    result_box.config(state="disabled")

    countdown_animation(3)

def update_timer():
    global elapsed_time, timer_running
    if timer_running:
        elapsed_time = time.time() - start_time
        timer_label.config(text=f"Time: {elapsed_time:.2f} sec")
        root.after(100, update_timer)

def countdown_animation(seconds):
    if seconds > 0:
        countdown_label.config(text=f"Starting in {seconds}...")
        play_sound("click")
        root.after(1000, countdown_animation, seconds-1)
    else:
        countdown_label.config(text="GO!!!")
        play_sound("click")
        typing_box.config(state="normal")
        typing_box.focus()
        global start_time, timer_running
        start_time = time.time()
        timer_running = True
        update_timer()
        root.after(800, lambda: countdown_label.config(text=""))

def submit_text():
    global timer_running, elapsed_time
    timer_running = False
    total_time = elapsed_time if elapsed_time>0 else 0.01
    typed = typing_box.get(1.0,"end").strip()

    words = len(typed.split())
    wpm = (words / total_time) * 60

    errors = edit_distance(current_sentence, typed)
    total_chars = len(current_sentence)
    accuracy = ((total_chars - errors)/total_chars)*100 if total_chars>0 else 0
    if accuracy < 0: accuracy = 0

    result_box.config(state="normal")
    result_box.delete(1.0,"end")
    result_box.insert("end",
        f"Time Taken : {total_time:.2f} sec\n"
        f"Speed       : {wpm:.2f} WPM\n"
        f"Accuracy    : {accuracy:.2f}%\n"
        f"Errors      : {errors}"
    )
    result_box.config(state="disabled")

    if accuracy>75:
        play_sound("success")
    else:
        play_sound("error")

# -------------------- GUI --------------------
root = tk.Tk()
root.title("⚡ Neon Typing Speed Test ⚡")
root.geometry("900x700")
root.configure(bg=BG_COLOR)

style = ttk.Style()
style.theme_use("clam")

title = tk.Label(root, text="⚡ Neon Typing Speed Test ⚡", bg=BG_COLOR, fg=NEON_BLUE, font=("Segoe UI",28,"bold"))
title.pack(pady=10)

main = tk.Frame(root, bg=FRAME_COLOR, padx=25, pady=15)
main.pack(padx=20, pady=10, fill="both", expand=True)

# LEVEL
level_frame = tk.Frame(main, bg=FRAME_COLOR)
level_frame.pack(pady=5)
tk.Label(level_frame,text="Select Level:",bg=FRAME_COLOR,fg=NEON_PURPLE,font=("Segoe UI",13,"bold")).grid(row=0,column=0,padx=5)
levels = ["Basic","Medium","Hard"]
for i,lvl in enumerate(levels):
    tk.Button(level_frame,text=lvl,bg=NEON_BLUE,fg="black",font=("Segoe UI",11,"bold"),width=10,command=lambda l=lvl: set_level(l)).grid(row=0,column=i+1,padx=5)

# Sentence
tk.Label(main,text="Sentence:",bg=FRAME_COLOR,fg=NEON_BLUE,font=("Segoe UI",14,"bold")).pack(anchor="w")
sentence_box = tk.Text(main,height=3,bg=TEXT_BG,fg=TEXT_FG,font=("Segoe UI",14),wrap="word",state="disabled")
sentence_box.pack(fill="x",pady=5)

# Typing Box (small)
tk.Label(main,text="Type Here:",bg=FRAME_COLOR,fg=NEON_BLUE,font=("Segoe UI",14,"bold")).pack(anchor="w")
typing_box = tk.Text(main,height=4,bg=TEXT_BG,fg=TEXT_FG,font=("Segoe UI",14),wrap="word")
typing_box.pack(fill="x",pady=5)

# Countdown and Timer
countdown_label = tk.Label(main,text="",bg=FRAME_COLOR,fg=NEON_PURPLE,font=("Segoe UI",10,"bold"))
countdown_label.pack(pady=5)
timer_label = tk.Label(main,text="Time: 0.00 sec",bg=FRAME_COLOR,fg=NEON_GREEN,font=("Segoe UI",16,"bold"))
timer_label.pack(pady=5)

# Buttons
btn_frame = tk.Frame(main,bg=FRAME_COLOR)
btn_frame.pack(pady=10)
tk.Button(btn_frame,text="New Sentence",bg=NEON_BLUE,fg="black",font=("Segoe UI",12,"bold"),width=15,command=generate_sentence).grid(row=0,column=0,padx=5)
tk.Button(btn_frame,text="Submit",bg=NEON_GREEN,fg="black",font=("Segoe UI",12,"bold"),width=12,command=submit_text).grid(row=0,column=1,padx=5)
tk.Button(btn_frame,text="Reset",bg=NEON_RED,fg="black",font=("Segoe UI",12,"bold"),width=12,command=lambda: typing_box.delete(1.0,"end")).grid(row=0,column=2,padx=5)

# Result
tk.Label(main,text="Results:",bg=FRAME_COLOR,fg=NEON_BLUE,font=("Segoe UI",14,"bold")).pack(anchor="w")
result_box = tk.Text(main,height=30,bg=TEXT_BG,fg=TEXT_FG,font=("Segoe UI",12),wrap="word",state="disabled")
result_box.pack(fill="x",pady=5)


generate_sentence()
root.mainloop()