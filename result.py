from tkinter import *
from data import *
import data as appdata
import menu
import random

# =====================================================
# RESULT DECORATIONS
# =====================================================
def add_decorations():

    emojis = [

        # TOP
        ("🎉",20,15),("✨",60,28),("🌟",100,15),("🥳",140,28),
        ("🎊",180,15),("🏆",220,28),("✨",260,15),("⭐",300,28),
        ("🎈",340,15),("🎖️",380,28),("💯",420,15),("🏅",460,28),
        ("🚀",500,15),("🌍",540,28),("📚",580,15),("🧠",620,28),
        ("🎮",660,15),("🥇",700,28),("🎉",740,15),("✨",780,28),

        # LEFT
        ("🎈",25,110),("⭐",45,160),("🏅",20,215),
        ("🎊",50,270),("🚀",25,325),("🌟",50,380),
        ("💖",20,435),("🎁",45,490),

        # RIGHT
        ("💯",835,110),("🏆",805,160),("✨",835,215),
        ("🎖️",805,270),("🥳",835,325),("🎉",805,380),
        ("⭐",835,435),("🎈",805,490),

        # CENTER
        ("☄️",120,90),("🌠",700,90),
        ("✨",150,450),("🌍",690,450),

        # BOTTOM
        ("🏆",90,540),("🥇",150,520),("💯",210,540),
        ("🎮",270,520),("🌍",330,540),("🚀",390,520),
        ("✨",450,540),("🎖️",510,520),("⭐",570,540),
        ("🎊",630,520),("🏅",690,540),("🌟",760,520)
    ]

    for e,x,y in emojis:
        Label(root,
              text=e,
              bg="#07162D",
              font=("Segoe UI Emoji",16)).place(x=x,y=y)


# =====================================================
# CONFETTI (PERFECT SCORE)
# =====================================================
def show_confetti():

    confetti = ["🎉","✨","🎊","⭐","💛","🌟"]

    for i in range(80):

        Label(root,
              text=random.choice(confetti),
              bg="#07162D",
              font=("Segoe UI Emoji",14)
        ).place(
            x=random.randint(0,850),
            y=random.randint(0,560)
        )
        # =====================================================
# RESULT PAGE
# =====================================================
def result_page():

    clear()
    root.config(bg="#07162D")
    add_decorations()

    total = len(appdata.questions)

    # 🎉 Confetti kapag perfect
    if appdata.score == total:
        show_confetti()

    
    # Save result
    try:
        with open(appdata.RESULT_FILE, "a", encoding="utf-8") as f:
            f.write("%s|%s|%s|%d|%d\n" % (
                appdata.student_name,
                appdata.student_section,
                appdata.selected_category,
                appdata.score,
                total
            ))
    except Exception as e:
        print("Error saving result:", e)


    # ================= TITLE =================
    Label(root,
          text="🏆 QUIZ COMPLETED 🏆",
          bg="#07162D",
          fg="white",
          font=("Arial",24,"bold")).pack(pady=(25,5))

    Label(root,
          text="Congratulations!",
          bg="#07162D",
          fg="#CBD5E1",
          font=("Arial",11)).pack()

    # ================= RESULT CARD =================
    card = Frame(root,
                 bg="#0F172A",
                 width=450,
                 height=300,
                 highlightbackground="#334155",
                 highlightthickness=2)

    card.pack(pady=15)
    card.pack_propagate(False)

    # Avatar
    Label(card,
          text=appdata.player_avatar,
          bg="#0F172A",
          font=("Segoe UI Emoji",50)).pack(pady=(12,0))

    Label(card,
          text=appdata.student_name,
          bg="#0F172A",
          fg="white",
          font=("Arial",18,"bold")).pack()

    Label(card,
          text="%s • %s"%(
              appdata.student_section,
              appdata.selected_category),
          bg="#0F172A",
          fg="#94A3B8",
          font=("Arial",10)).pack()

    # Big Score
    Label(card,
          text="%d / %d"%(appdata.score,total),
          bg="#0F172A",
          fg="white",
          font=("Arial",42,"bold")).pack(pady=10)

    # Medal
    if appdata.score == total:
        medal = "👑 PERFECT GENIUS"
        color = "#FACC15"

    elif appdata.score >= 9:
        medal = "🥇 QUIZ MASTER"
        color = "#FACC15"

    elif appdata.score >= 7:
        medal = "🥈 SMART THINKER"
        color = "#60A5FA"

    elif appdata.score >= 5:
        medal = "🥉 RISING STAR"
        color = "#FB923C"

    else:
        medal = "💪 KEEP PRACTICING"
        color = "#EF4444"

    Label(card,
          text=medal,
          bg="#0F172A",
          fg=color,
          font=("Arial",14,"bold")).pack()

    Label(card,
          text="✨ Thanks for playing QuizVerse! ✨",
          bg="#0F172A",
          fg="#CBD5E1",
          font=("Arial",9)).pack(pady=8)

    # ================= BUTTONS =================
    Button(root,
           text="🔄 PLAY AGAIN",
           bg="#2563EB",
           fg="white",
           relief="flat",
           width=22,
           font=("Arial",11,"bold"),
           command=menu.category_page).pack(pady=6)

    Button(root,
           text="🏠 MAIN MENU",
           bg="#475569",
           fg="white",
           relief="flat",
           width=22,
           font=("Arial",11,"bold"),
           command=menu.main_menu).pack()