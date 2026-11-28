from tkinter import *
from data import *
import menu

# =====================================================
# LEADERBOARD DECORATIONS
# =====================================================
def add_decorations():

    emojis = [

        # ===== TOP =====
        ("💻",20,15),("⭐",60,28),("🧠",100,15),("📚",140,28),
        ("🧪",180,15),("🧮",220,28),("🌍",260,15),("🎯",300,28),
        ("🚀",340,15),("✨",380,28),("⚡",420,15),("🎮",460,28),
        ("🏆",500,15),("🌟",540,28),("📖",580,15),("🎓",620,28),
        ("💡",660,15),("🔬",700,28),("🛰️",740,15),("🖥️",780,28),

        # ===== LEFT =====
        ("📘",20,95),("⚡",45,145),("🎯",20,195),
        ("✨",45,245),("📚",20,295),("🧠",45,345),
        ("🚀",20,395),("🎮",45,445),("🏅",20,495),

        # ===== RIGHT =====
        ("🔬",835,95),("💡",805,145),("🛰️",835,195),
        ("🌟",805,245),("📊",835,295),("⭐",805,345),
        ("🏆",835,395),("✨",805,445),("💯",835,495),

        # ===== FLOATING =====
        ("☄️",120,80),("🌠",700,80),
        ("🎈",130,430),("🌍",690,430),
        ("✨",260,110),("⭐",610,110),
        ("🚀",150,500),("🎊",680,500),

        # ===== BOTTOM =====
        ("🏆",80,540),("🥇",140,520),("💯",200,540),
        ("🎮",260,520),("🌍",320,540),("🚀",380,520),
        ("✨",440,540),("🎖️",500,520),("⭐",560,540),
        ("🎊",620,520),("🏅",680,540),("🌟",740,520)
    ]

    for e,x,y in emojis:
        Label(root,
              text=e,
              bg="#07162D",
              font=("Segoe UI Emoji",16)).place(x=x,y=y)
# =====================================================
# LEADERBOARD PAGE
# =====================================================
def leaderboard_page():

    clear()
    root.config(bg="#07162D")
    add_decorations()

    # Floating title emojis
    Label(root,text="👑",bg="#07162D",
          font=("Segoe UI Emoji",22)).place(x=160,y=55)

    Label(root,text="🏆",bg="#07162D",
          font=("Segoe UI Emoji",22)).place(x=690,y=55)

    # TITLE
    Label(root,
          text="LEADERBOARD",
          bg="#07162D",
          fg="white",
          font=("Arial",24,"bold")).pack(pady=(25,5))

    Label(root,
          text="Top Players of QuizVerse",
          bg="#07162D",
          fg="#CBD5E1",
          font=("Arial",10)).pack()

    # Category buttons
    top = Frame(root,bg="#07162D")
    top.pack(pady=10)

    board = Frame(root,
                  bg="#0F172A",
                  width=740,
                  height=340,
                  highlightbackground="#334155",
                  highlightthickness=2)

    board.pack()
    board.pack_propagate(False)

    current = "Computer"

    def show(category):

        nonlocal current
        current = category

        for w in board.winfo_children():
            w.destroy()

        Label(board,
              text="🏅 TOP 5 • " + category,
              bg="#0F172A",
              fg="#60A5FA",
              font=("Arial",16,"bold")).pack(pady=10)

        
        records = []

        try:
            with open(RESULT_FILE, "r", encoding="utf-8-sig") as f:
                for line in f:
                    p = line.strip().split("|")

                    if len(p) == 5 and p[2] == category:
                        records.append([
                            p[0],
                            p[1],
                            int(p[3]),
                            int(p[4])
                        ])

        except Exception as e:
            print("Error loading records:", e)


        records.sort(key=lambda x:x[2],reverse=True)

        if len(records)==0:

            Label(board,
                  text="😢 No Records Yet",
                  bg="#0F172A",
                  fg="white",
                  font=("Arial",12)).pack(pady=70)
            return

        medals=["👑","🥈","🥉","🎖️","🏅"]

        colors=[
            "#D4AF37",
            "#94A3B8",
            "#CD7F32",
            "#2563EB",
            "#334155"
        ]

        for i,r in enumerate(records[:5]):

            card=Frame(board,
                       bg=colors[i],
                       width=680,
                       height=52)

            card.pack(pady=5)
            card.pack_propagate(False)

            Label(card,
                  text=medals[i],
                  bg=colors[i],
                  fg="white",
                  font=("Segoe UI Emoji",22)).pack(
                      side="left",
                      padx=12)

            info=Frame(card,bg=colors[i])
            info.pack(side="left")

            Label(info,
                  text=r[0],
                  bg=colors[i],
                  fg="white",
                  font=("Arial",11,"bold")).pack(anchor="w")

            Label(info,
                  text="🎓 " + r[1],
                  bg=colors[i],
                  fg="#F8FAFC",
                  font=("Arial",8)).pack(anchor="w")

            Label(card,
                  text="⭐ %d/%d"%(r[2],r[3]),
                  bg=colors[i],
                  fg="white",
                  font=("Arial",14,"bold")).pack(
                      side="right",
                      padx=15)

    # Category emoji buttons
    Button(top,text="💻",
           bg="#2563EB",fg="white",
           relief="flat",width=3,
           font=("Segoe UI Emoji",16),
           command=lambda:show("Computer")).grid(row=0,column=0,padx=6)

    Button(top,text="🧪",
           bg="#059669",fg="white",
           relief="flat",width=3,
           font=("Segoe UI Emoji",16),
           command=lambda:show("Science")).grid(row=0,column=1,padx=6)

    Button(top,text="🧮",
           bg="#EA580C",fg="white",
           relief="flat",width=3,
           font=("Segoe UI Emoji",16),
           command=lambda:show("Math")).grid(row=0,column=2,padx=6)

    Button(top,text="🌍",
           bg="#7C3AED",fg="white",
           relief="flat",width=3,
           font=("Segoe UI Emoji",16),
           command=lambda:show("General")).grid(row=0,column=3,padx=6)

    # Default category
    show(current)

    # Back
    Button(root,
           text="🏠 BACK TO MENU",
           bg="#475569",
           fg="white",
           relief="flat",
           width=20,
           font=("Arial",10,"bold"),
           command=menu.main_menu).pack(pady=12)