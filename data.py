from tkinter import *
import os
import random

ADMIN_PASSWORD = "admin123"

# ==========================
# WINDOW
# ==========================

root = Tk()
root.title("QuizVerse")

# QuizVerse PNG Icon
icon_path = os.path.join(os.path.dirname(__file__), "quizverse.png")
root.icon_image = PhotoImage(file=icon_path)
root.iconphoto(True, root.icon_image)


# Window size
WIDTH = 900
HEIGHT = 600

# Center of screen
screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()

x = (screen_w // 2) - (WIDTH // 2)
y = (screen_h // 2) - (HEIGHT // 2)

root.geometry(f"{WIDTH}x{HEIGHT}+{x}+{y}")
root.resizable(False, False)

# ==========================
# COLORS
# ==========================

BG = "#07162D"
BLUE = "#2563EB"
GREEN = "#059669"
ORANGE = "#EA580C"
PURPLE = "#7C3AED"
RED = "#DC2626"

# ==========================
# FILES
# ==========================



# FILES
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTION_FILE = os.path.join(BASE_DIR, "questions.txt")
RESULT_FILE = os.path.join(BASE_DIR, "results.txt")

if not os.path.exists(QUESTION_FILE):
    open(QUESTION_FILE,"w").close()

if not os.path.exists(RESULT_FILE):
    open(RESULT_FILE,"w").close()

# ==========================
# GLOBALS
# ==========================

student_name = ""
student_section = ""
selected_category = ""

questions = []
current = 0
score = 0

# ==========================
# TIMER
# ==========================
timer_job = None
time_left = 15

# Player Info
player_avatar = "👨‍🎓"

# Streak
streak = 0
# ==========================
# CLEAR
# ==========================

def clear():
    for widget in root.winfo_children():
        widget.destroy()

# compatibility
clean = clear

# ==========================
# LOAD QUESTIONS
# ==========================

def load_questions(category):

    data=[]

    try:
        file=open(QUESTION_FILE,"r")

        for line in file:

            p=line.strip().split("|")

            if len(p)==7 and p[0]==category:

                data.append({
                    "question":p[1],
                    "A":p[2],
                    "B":p[3],
                    "C":p[4],
                    "D":p[5],
                    "answer":p[6]
                })

        file.close()

    except:
        pass

    random.shuffle(data)
    return data