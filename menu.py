from tkinter import *
from tkinter import messagebox
from data import *
import data as appdata
import leaderboard
import admin
import random
import re

avatars = ["👨‍🎓","👩‍🎓","🧑‍💻","🤓","😎","🐼","🦊","🐯"]
appdata.player_avatar = random.choice(avatars)

# =====================================================
# FLOATING EMOJI DECORATIONS
# =====================================================
def add_decorations():

    decor = [

        # TOP
        ("🧠",20,15), ("⭐",55,30), ("💻",95,15), ("📚",135,30),
        ("🧪",175,15), ("🧮",215,30), ("🌍",255,15), ("🎯",295,30),
        ("🚀",335,15), ("✨",375,30), ("⚡",415,15), ("🎮",455,30),
        ("🏆",495,15), ("🌟",535,30), ("📖",575,15), ("🎓",615,30),
        ("💡",655,15), ("🔬",695,30), ("🛰️",735,15), ("🖥️",775,30),
        ("📊",815,15),

        # LEFT
        ("📘",18,95), ("⚡",50,135), ("🎯",25,175), ("🧬",55,215),
        ("📐",18,255), ("✨",50,295), ("🚀",25,335), ("📚",55,375),
        ("💻",18,415), ("⭐",50,455), ("🎮",25,495),

        # RIGHT
        ("🔬",835,95), ("🌟",800,135), ("🛰️",835,175), ("💡",800,215),
        ("📊",835,255), ("✨",800,295), ("🎈",835,335), ("🖥️",800,375),
        ("🏆",835,415), ("⭐",800,455), ("💯",835,495),

        # FLOATING
        ("☄️",120,85), ("🌠",710,85),
        ("✨",145,205), ("⚡",700,205),
        ("🎯",135,285), ("🚀",690,285),
        ("📚",150,365), ("🌍",675,365),

        # BOTTOM
        ("🏅",80,545), ("🎮",140,525), ("🧠",200,545),
        ("📚",260,525), ("🏆",320,545), ("💯",380,525),
        ("🌍",440,545), ("🧪",500,525), ("🧮",560,545),
        ("⭐",620,525), ("✨",680,545), ("🚀",740,525),
        ("🎓",800,545)
    ]

    for emoji,x,y in decor:
        Label(root,
              text=emoji,
              bg="#07162D",
              font=("Segoe UI Emoji",16)).place(x=x,y=y)


# =====================================================
# MENU BUTTON
# =====================================================
def menu_button(parent,color,emoji,text,command):

    card = Frame(parent,
                 bg=color,
                 width=310,
                 height=62,
                 cursor="hand2")

    card.pack(pady=8)
    card.pack_propagate(False)

    Label(card,
          text=emoji,
          bg=color,
          fg="white",
          font=("Segoe UI Emoji",20)).pack(side="left",padx=16)

    Frame(card,bg="white",width=1,height=40).pack(side="left")

    lbl = Label(card,
                text=text,
                bg=color,
                fg="white",
                font=("Arial",13,"bold"))

    lbl.pack(side="left",padx=18)

    def click(e):
        command()

    card.bind("<Button-1>",click)
    lbl.bind("<Button-1>",click)
# =====================================================
# MAIN MENU
# =====================================================
def main_menu():

    clear()
    root.config(bg="#07162D")
    add_decorations()

    # Floating emojis near title
    Label(root,text="🎓",bg="#07162D",
          font=("Segoe UI Emoji",20)).place(x=150,y=60)

    Label(root,text="🚀",bg="#07162D",
          font=("Segoe UI Emoji",20)).place(x=710,y=60)

    Label(root,text="🌟",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=100,y=110)

    Label(root,text="✨",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=760,y=110)

    # TITLE
    Label(root,
          text="CALOOCAN ACADEMIC CENTER",
          bg="#07162D",
          fg="white",
          font=("Arial",16,"bold")).pack(pady=(35,0))

    Label(root,
          text="QUIZVERSE",
          bg="#07162D",
          fg="#60A5FA",
          font=("Arial",36,"bold")).pack()

    Label(root,
          text="Quiz Bee Application",
          bg="#07162D",
          fg="#CBD5E1",
          font=("Arial",11)).pack(pady=(0,20))

    # Extra floating emojis around menu
    Label(root,text="🎯",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=150,y=180)

    Label(root,text="📚",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=690,y=180)

    Label(root,text="⚡",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=120,y=300)

    Label(root,text="💻",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=710,y=300)

    Label(root,text="🧪",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=160,y=420)

    Label(root,text="🌍",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=680,y=420)

    # MENU
    menu = Frame(root,bg="#07162D")
    menu.pack()

    menu_button(menu,"#2563EB","▶️","START QUIZ",register_page)
    menu_button(menu,"#F59E0B","🏆","LEADERBOARD",leaderboard.leaderboard_page)
    menu_button(menu,"#7C3AED","⚙️","ADMIN PANEL",admin.admin_login)
    menu_button(menu,"#DC2626","🚪","EXIT",root.destroy)

    Label(root,
          text="Created by: QuizVerse",
          bg="#07162D",
          fg="#64748B",
          font=("Arial",9)).pack(side="bottom",pady=8)
# =====================================================
# REGISTER PAGE
# =====================================================

# =====================================================
# REGISTER PAGE
# =====================================================
def register_page():

    clear()
    root.config(bg="#07162D")
    add_decorations()

    # Floating emojis
    Label(root,text="👤",bg="#07162D",
          font=("Segoe UI Emoji",22)).place(x=150,y=70)

    Label(root,text="📝",bg="#07162D",
          font=("Segoe UI Emoji",20)).place(x=710,y=70)

    Label(root,text="📚",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=95,y=145)

    Label(root,text="✨",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=760,y=145)

    Label(root,text="🎓",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=130,y=270)

    Label(root,text="💡",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=710,y=270)

    Label(root,text="🏅",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=170,y=455)

    Label(root,text="🚀",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=680,y=455)

    # Title
    Label(root,
          text="PLAYER REGISTRATION",
          bg="#07162D",
          fg="white",
          font=("Arial",22,"bold")).pack(pady=28)

    # Form Card
    card = Frame(root,
                 bg="#0F172A",
                 width=420,
                 height=240,
                 highlightbackground="#334155",
                 highlightthickness=2)

    card.pack()
    card.pack_propagate(False)

    Label(card,
          text="Full Name",
          bg="#0F172A",
          fg="white",
          font=("Arial",11,"bold")).pack(pady=(20,5))

    name = Entry(card,
                 width=32,
                 font=("Arial",12),
                 justify="center")
    name.pack()

    Label(card,
          text="Grade & Section",
          bg="#0F172A",
          fg="white",
          font=("Arial",11,"bold")).pack(pady=(18,5))

    section = Entry(card,
                    width=32,
                    font=("Arial",12),
                    justify="center")
    section.pack()

    # Validate player information
    def proceed():

        student = name.get().strip()
        student_section = section.get().strip()

        if student == "" or student_section == "":
            messagebox.showwarning(
                "Warning",
                "Complete all fields!"
            )
            return

        # Allow letters, spaces, hyphens, apostrophes, and periods
        pattern = r"[A-Za-z]+(?:[ .'-][A-Za-z]+)*\.?"

        if not re.fullmatch(pattern, student):
            messagebox.showerror(
                "Invalid Name",
                "Please enter a valid name.\n"
                "Numbers are not allowed.\n"
                "Suffixes like Jr., Sr., II, III, and IV are accepted."
            )
            return

        appdata.student_name = student
        appdata.student_section = student_section

        category_page()

    # CONTINUE BUTTON
    Button(card,
           text="CONTINUE",
           bg="#2563EB",
           fg="white",
           relief="flat",
           width=24,
           font=("Arial",11,"bold"),
           command=proceed).pack(pady=(22,8))

    # BACK BUTTON
    Button(card,
           text="BACK",
           bg="#475569",
           fg="white",
           relief="flat",
           width=24,
           command=main_menu).pack()

# =====================================================
# CATEGORY CARD
# =====================================================
def category_card(parent, color, emoji, text, command):

    card = Frame(parent,
                 bg=color,
                 width=170,
                 height=150,
                 cursor="hand2")
    card.grid_propagate(False)

    Label(card,
          text=emoji,
          bg=color,
          fg="white",
          font=("Segoe UI Emoji",34)).place(
          relx=0.5,
          rely=0.35,
          anchor="center")

    Label(card,
          text=text,
          bg=color,
          fg="white",
          font=("Arial",12,"bold")).place(
          relx=0.5,
          rely=0.78,
          anchor="center")

    def click(event):
        command()
        return "break"

    card.bind("<Button-1>", click)

    for widget in card.winfo_children():
        widget.bind("<Button-1>", click)

    return card
# =====================================================
# CATEGORY PAGE
# =====================================================
def category_page():

    clear()
    root.config(bg="#07162D")
    add_decorations()

    # Floating emojis
    Label(root,text="🎯",bg="#07162D",
          font=("Segoe UI Emoji",20)).place(x=150,y=55)

    Label(root,text="🧠",bg="#07162D",
          font=("Segoe UI Emoji",20)).place(x=700,y=55)

    Label(root,text="✨",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=95,y=120)

    Label(root,text="⭐",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=760,y=120)

    Label(root,text="🚀",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=120,y=280)

    Label(root,text="📚",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=725,y=280)

    Label(root,text="💯",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=170,y=465)

    Label(root,text="🏆",bg="#07162D",
          font=("Segoe UI Emoji",18)).place(x=670,y=465)

    # Title
    Label(root,
          text="CHOOSE YOUR CATEGORY",
          bg="#07162D",
          fg="white",
          font=("Arial",24,"bold")).pack(pady=(25,5))

    Label(root,
          text="Select one category to begin the quiz",
          bg="#07162D",
          fg="#CBD5E1",
          font=("Arial",10)).pack()

    # Grid
    grid = Frame(root,bg="#07162D")
    grid.pack(pady=18)

    def choose(cat):

        appdata.selected_category = cat
        appdata.current = 0
        appdata.score = 0

        appdata.questions = load_questions(cat)

        from quiz import quiz_page
        quiz_page()

    # Row 1
    category_card(grid,
                  "#2563EB",
                  "💻",
                  "Computer",
                  lambda: choose("Computer")
    ).grid(row=0,column=0,padx=15,pady=15)

    category_card(grid,
                  "#059669",
                  "🧪",
                  "Science",
                  lambda: choose("Science")
    ).grid(row=0,column=1,padx=15,pady=15)

    # Row 2
    category_card(grid,
                  "#EA580C",
                  "🧮",
                  "Math",
                  lambda: choose("Math")
    ).grid(row=1,column=0,padx=15,pady=15)

    category_card(grid,
                  "#7C3AED",
                  "🌍",
                  "General",
                  lambda: choose("General")
    ).grid(row=1,column=1,padx=15,pady=15)

    Button(root,
           text="BACK",
           bg="#475569",
           fg="white",
           relief="flat",
           width=20,
           font=("Arial",10,"bold"),
           command=register_page).pack(pady=8)