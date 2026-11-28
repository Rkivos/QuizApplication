from tkinter import *
from data import *
import data as appdata

# =====================================================
# FLOATING EMOJIS
# =====================================================
def add_decorations():

    decor=[

        # TOP
        ("🧠",20,75),("⭐",60,90),("💻",100,75),("📚",140,90),
        ("🧪",180,75),("🧮",220,90),("🌍",260,75),("🎯",300,90),
        ("🚀",340,75),("✨",380,90),("⚡",420,75),("🎮",460,90),
        ("🏆",500,75),("🌟",540,90),("📖",580,75),("🎓",620,90),
        ("💡",660,75),("🔬",700,90),("🛰️",740,75),("🖥️",780,90),

        # LEFT
        ("📘",18,140),("⚡",45,190),("🎯",20,250),("✨",45,310),
        ("📚",20,370),("🧠",45,430),("🚀",20,490),

        # RIGHT
        ("🔬",835,140),("💡",805,190),("🛰️",835,250),("🌟",805,310),
        ("📊",835,370),("⭐",805,430),("🏅",835,490),

        # CENTER
        ("☄️",120,120),("🌠",700,120),
        ("🎈",120,300),("💻",720,300),
        ("📖",140,450),("🌍",690,450)
    ]

    for e,x,y in decor:
        Label(root,text=e,
              bg="#07162D",
              font=("Segoe UI Emoji",16)).place(x=x,y=y)


# =====================================================
# QUIZ PAGE
# =====================================================
def quiz_page():

    try:
        if appdata.timer_job:
            root.after_cancel(appdata.timer_job)
    except:
        pass

    clear()
    root.config(bg="#07162D")
    add_decorations()

    if len(appdata.questions)==0:
        Label(root,
              text="NO QUESTIONS FOUND",
              bg="#07162D",
              fg="white",
              font=("Arial",22,"bold")).pack(pady=150)
        return

    if appdata.current>=len(appdata.questions):
        from result import result_page
        result_page()
        return

    q=appdata.questions[appdata.current]
    appdata.time_left=15

    # =====================================================
    # TOP BAR
    # =====================================================
    top=Frame(root,bg="#2563EB",height=70)
    top.pack(fill="x")
    top.pack_propagate(False)

    # PLAYER
    Label(top,
          text="👤 "+appdata.student_name,
          bg="#2563EB",
          fg="white",
          font=("Arial",11,"bold")).place(x=15,y=8)

    Label(top,
          text="📚 "+appdata.selected_category,
          bg="#2563EB",
          fg="#DBEAFE",
          font=("Arial",9)).place(x=15,y=32)

    # TIMER
    Label(top,
          text="⏱ TIME",
          bg="#2563EB",
          fg="#DBEAFE",
          font=("Arial",9,"bold")).place(relx=0.5,y=6,anchor="n")

    timer=Label(top,
                text="15",
                bg="#2563EB",
                fg="#FACC15",
                font=("Arial",24,"bold"))
    timer.place(relx=0.5,y=24,anchor="n")

    # SCORE
    Label(top,
          text="⭐ SCORE",
          bg="#2563EB",
          fg="#DBEAFE",
          font=("Arial",9,"bold")).place(x=735,y=8)

    score_label=Label(top,
                      text=str(appdata.score),
                      bg="#2563EB",
                      fg="white",
                      font=("Arial",18,"bold"))
    score_label.place(x=775,y=28)

    # QUESTION COUNT
    Label(top,
      text="📝 Question %d/%d"%(appdata.current+1,
                                len(appdata.questions)),
      bg="#2563EB",
      fg="#DBEAFE",
      font=("Arial",8,"bold")).place(x=675,y=56)

    # =====================================================
    # PROGRESS BAR
    # =====================================================
    progress=Frame(root,bg="#233A5C",width=620,height=8)
    progress.pack(pady=18)
    progress.pack_propagate(False)

    fill=int(((appdata.current+1)/len(appdata.questions))*620)

    Frame(progress,bg="#60A5FA",
          width=fill,height=8).pack(side="left")

    # =====================================================
    # QUESTION CARD
    # =====================================================
    card=Frame(root,
               bg="#0F172A",
               width=720,
               height=120,
               highlightbackground="#334155",
               highlightthickness=2)

    card.pack(pady=10)
    card.pack_propagate(False)

    Label(card,
          text=q["question"],
          wraplength=650,
          justify="center",
          bg="#0F172A",
          fg="white",
          font=("Arial",16,"bold")).pack(pady=34)

    buttons={}
    answered=False

    # =====================================================
    # NEXT
    # =====================================================
    def next_question():

        appdata.current+=1
        quiz_page()

    # =====================================================
    # CHOOSE
    # =====================================================
    def choose(letter):

        nonlocal answered

        if answered:
            return

        answered=True

        try:
            root.after_cancel(appdata.timer_job)
        except:
            pass

        for b in buttons.values():
            b.config(state="disabled")

        # Green correct
        buttons[q["answer"]].config(bg="#16A34A")

        if letter==q["answer"]:

            appdata.score+=1
            score_label.config(text=str(appdata.score))

        else:

            buttons[letter].config(bg="#DC2626")

        root.after(1000,next_question)

    # =====================================================
    # CHOICE BUTTON
    # =====================================================
    def make_btn(letter,text):

        btn=Button(root,
                   text="%s. %s"%(letter,text),
                   bg="#1E293B",
                   fg="white",
                   relief="flat",
                   activebackground="#2563EB",
                   activeforeground="white",
                   anchor="w",
                   padx=15,
                   pady=12,
                   width=42,
                   font=("Arial",11,"bold"),
                   command=lambda:choose(letter))

        btn.pack(pady=5)

        buttons[letter]=btn

    make_btn("A",q["A"])
    make_btn("B",q["B"])
    make_btn("C",q["C"])
    make_btn("D",q["D"])

    # =====================================================
    # TIMER
    # =====================================================
    def countdown():

        timer.config(text=str(appdata.time_left))

        if answered:
            return

        if appdata.time_left==0:

            buttons[q["answer"]].config(bg="#16A34A")

            for b in buttons.values():
                b.config(state="disabled")

            root.after(1000,next_question)
            return

        appdata.time_left-=1
        appdata.timer_job=root.after(1000,countdown)

    countdown()