
from tkinter import *
from tkinter import messagebox, simpledialog
import hashlib
import os
import menu
from data import *

ADMIN_PASSWORD = "admin123"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PASSWORD_FILE = os.path.join(BASE_DIR, "admin_password.txt")

SECURITY_QUESTION = "Who developed this application?"
SECURITY_ANSWER = "Mark Marcos"


# ==========================================
# FILE HELPERS
# ==========================================
def read_lines_safely(path):
    try:
        with open(path, "r", encoding="utf-8-sig") as file:
            return file.readlines()
    except UnicodeDecodeError:
        with open(path, "r", encoding="cp1252") as file:
            return file.readlines()


def password_hash(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def get_admin_password_hash():
    try:
        with open(PASSWORD_FILE, "r", encoding="utf-8") as file:
            return file.read().strip()
    except FileNotFoundError:
        return password_hash(ADMIN_PASSWORD)


# ==========================================
# DECORATIONS
# ==========================================
def add_decorations():
    emojis = [
        ("⚙️", 20, 15), ("🛡️", 60, 28), ("💻", 100, 15),
        ("🔐", 140, 28), ("🧠", 180, 15), ("📊", 220, 28),
        ("⭐", 260, 15), ("🚀", 300, 28), ("✨", 340, 15),
        ("🛰️", 380, 28), ("📚", 420, 15), ("🔬", 460, 28),
        ("💡", 500, 15), ("🎮", 540, 28), ("🏆", 580, 15),
        ("🌟", 620, 28), ("📖", 660, 15), ("🎓", 700, 28),
        ("💯", 740, 15), ("🎉", 780, 28),
        ("⚡", 20, 95), ("🧾", 40, 145), ("⭐", 20, 205),
        ("📚", 40, 265), ("🚀", 20, 325), ("💻", 40, 385),
        ("🧠", 20, 445), ("🏅", 40, 505),
        ("🔬", 835, 95), ("✨", 805, 145), ("📊", 835, 205),
        ("🛰️", 805, 265), ("🌍", 835, 325), ("💡", 805, 385),
        ("🎮", 835, 445), ("🏆", 805, 505)
    ]

    for emoji, x, y in emojis:
        Label(
            root,
            text=emoji,
            bg="#07162D",
            font=("Segoe UI Emoji", 16)
        ).place(x=x, y=y)


# ==========================================
# REFRESH DASHBOARD
# ==========================================
def refresh_admin_dashboard():
    admin_panel()


# ==========================================
# ADMIN LOGIN
# ==========================================
def admin_login():
    clear()
    root.config(bg="#07162D")
    add_decorations()

    Label(
        root, text="⚙️ ADMIN PANEL",
        bg="#07162D", fg="white",
        font=("Arial", 24, "bold")
    ).pack(pady=(30, 5))

    Label(
        root, text="Authorized Users Only",
        bg="#07162D", fg="#CBD5E1",
        font=("Arial", 10)
    ).pack()

    card = Frame(
        root, bg="#0F172A", width=390, height=350,
        highlightbackground="#334155", highlightthickness=2
    )
    card.pack(pady=28)
    card.pack_propagate(False)

    Label(
        card, text="🔐", bg="#0F172A",
        font=("Segoe UI Emoji", 42)
    ).pack(pady=(18, 5))

    Label(
        card, text="Administrator Login",
        bg="#0F172A", fg="white",
        font=("Arial", 14, "bold")
    ).pack()

    Label(
        card, text="Password",
        bg="#0F172A", fg="#CBD5E1",
        font=("Arial", 10)
    ).pack(pady=(15, 5))

    password = Entry(
        card, show="•", width=25,
        justify="center", font=("Arial", 12)
    )
    password.pack()

    def toggle_password():
        if password.cget("show") == "•":
            password.config(show="")
        else:
            password.config(show="•")

    Checkbutton(
        card,
        text="Show Password",
        bg="#0F172A", fg="#CBD5E1",
        selectcolor="#1F2937",
        activebackground="#0F172A",
        activeforeground="white",
        font=("Arial", 9),
        command=toggle_password
    ).pack(pady=(3, 0))

    def login():
        if password_hash(password.get()) == get_admin_password_hash():
            admin_panel()
        else:
            messagebox.showerror(
                "Access Denied", "Incorrect Password!"
            )

    def forgot_password():
        answer = simpledialog.askstring(
            "Forgot Password", SECURITY_QUESTION, parent=root
        )

        if answer is None:
            return

        if answer.strip().lower() != SECURITY_ANSWER.strip().lower():
            messagebox.showerror(
                "Incorrect Answer",
                "The security answer is incorrect.",
                parent=root
            )
            return

        new_password = simpledialog.askstring(
            "Reset Password",
            "Enter your new admin password:",
            show="•",
            parent=root
        )

        if not new_password:
            messagebox.showwarning(
                "Missing Password",
                "Password cannot be empty.",
                parent=root
            )
            return

        confirm_password = simpledialog.askstring(
            "Confirm Password",
            "Enter your new password again:",
            show="•",
            parent=root
        )

        if confirm_password != new_password:
            messagebox.showerror(
                "Password Mismatch",
                "The passwords do not match.",
                parent=root
            )
            return

        try:
            with open(PASSWORD_FILE, "w", encoding="utf-8") as file:
                file.write(password_hash(new_password))

            messagebox.showinfo(
                "Password Updated",
                "Your admin password has been changed successfully.",
                parent=root
            )
        except OSError as e:
            messagebox.showerror(
                "Error",
                "Unable to save the new password:\n" + str(e),
                parent=root
            )

    Button(
        card, text="🚪 LOGIN",
        bg="#2563EB", fg="white",
        relief="flat", width=22,
        font=("Arial", 11, "bold"),
        command=login
    ).pack(pady=(18, 5))

    Button(
        card, text="🔑 FORGOT PASSWORD?",
        bg="#0F172A", fg="#60A5FA",
        activebackground="#1E293B",
        activeforeground="white",
        relief="flat", width=22,
        font=("Arial", 9, "bold"),
        command=forgot_password
    ).pack(pady=3)

    Button(
        card, text="🏠 BACK TO MENU",
        bg="#475569", fg="white",
        relief="flat", width=22,
        font=("Arial", 10),
        command=menu.main_menu
    ).pack(pady=5)


# ==========================================
# ADMIN DASHBOARD
# ==========================================
def admin_panel():
    clear()
    root.config(bg="#07162D")
    add_decorations()

    # Load player records from the correct file
    records = []

    try:
        for line in read_lines_safely(RESULT_FILE):
            p = line.strip().split("|")

            if len(p) == 5:
                records.append(p)

    except Exception as e:
        messagebox.showerror(
            "File Error",
            "Unable to load player records:\n" + str(e)
        )

    # Highest score
    highest = 0

    for record in records:
        try:
            if int(record[3]) > highest:
                highest = int(record[3])
        except ValueError:
            pass

    # Count valid questions
    question_count = 0

    try:
        for line in read_lines_safely(QUESTION_FILE):
            if len(line.strip().split("|")) == 7:
                question_count += 1
    except Exception as e:
        messagebox.showerror(
            "File Error",
            "Unable to load questions:\n" + str(e)
        )

    Label(
        root, text="📊 ADMIN DASHBOARD",
        bg="#07162D", fg="white",
        font=("Arial", 22, "bold")
    ).pack(pady=(18, 8))

    # Statistics cards
    stat = Frame(root, bg="#07162D")
    stat.pack()

    def stat_card(parent, color, emoji, title, value):
        card = Frame(parent, bg=color, width=170, height=80)
        card.grid_propagate(False)

        Label(
            card, text=emoji, bg=color,
            font=("Segoe UI Emoji", 20)
        ).place(x=12, y=8)

        Label(
            card, text=title, bg=color,
            fg="white", font=("Arial", 9)
        ).place(x=48, y=10)

        Label(
            card, text=str(value), bg=color,
            fg="white", font=("Arial", 20, "bold")
        ).place(x=48, y=35)

        return card

    stat_card(
        stat, "#2563EB", "👥", "Players", len(records)
    ).grid(row=0, column=0, padx=6)

    stat_card(
        stat, "#059669", "🏆", "Highest", highest
    ).grid(row=0, column=1, padx=6)

    stat_card(
        stat, "#EA580C", "📚", "Questions", question_count
    ).grid(row=0, column=2, padx=6)

    stat_card(
        stat, "#7C3AED", "⭐", "Records", len(records)
    ).grid(row=0, column=3, padx=6)

    # Search bar
    search_frame = Frame(root, bg="#07162D")
    search_frame.pack(pady=10)

    Label(
        search_frame, text="🔍 Search Player",
        bg="#07162D", fg="white",
        font=("Arial", 10, "bold")
    ).grid(row=0, column=0, padx=5)

    search = Entry(search_frame, width=30, font=("Arial", 10))
    search.grid(row=0, column=1)

    # Main frame
    main = Frame(root, bg="#07162D")
    main.pack()

    # Left: player records
    left = Frame(
        main, bg="#0F172A", width=430, height=260,
        highlightbackground="#334155", highlightthickness=2
    )
    left.grid(row=0, column=0, padx=8)
    left.grid_propagate(False)

    Label(
        left, text="👥 PLAYER RECORDS",
        bg="#0F172A", fg="#60A5FA",
        font=("Arial", 12, "bold")
    ).pack(pady=6)

    holder = Frame(left, bg="#0F172A")
    holder.pack(fill="both", expand=True, padx=6, pady=4)

    canvas = Canvas(holder, bg="#0F172A", highlightthickness=0)
    scrollbar = Scrollbar(holder, orient="vertical", command=canvas.yview)
    list_frame = Frame(canvas, bg="#0F172A")

    canvas.create_window((0, 0), window=list_frame, anchor="nw")

    list_frame.bind(
        "<Configure>",
        lambda event: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Right: record preview
    right = Frame(
        main, bg="#0F172A", width=250, height=260,
        highlightbackground="#334155", highlightthickness=2
    )
    right.grid(row=0, column=1, padx=8)
    right.grid_propagate(False)

    Label(
        right, text="👀 RECORD PREVIEW",
        bg="#0F172A", fg="#FACC15",
        font=("Arial", 12, "bold")
    ).pack(pady=8)

    preview = Label(
        right, text="Select a player",
        bg="#0F172A", fg="white",
        justify=LEFT, wraplength=210,
        font=("Arial", 10)
    )
    preview.pack(pady=15)

    selected = {"index": None}

    # Refresh player list
    def refresh(*args):
        for widget in list_frame.winfo_children():
            widget.destroy()

        keyword = search.get().lower()

        for i, row in enumerate(records):
            if keyword not in row[0].lower():
                continue

            Button(
                list_frame,
                text="👤 %-18s   ⭐ %s/%s" % (row[0], row[3], row[4]),
                anchor="w", width=42, relief="flat",
                bg="#1F2937", fg="white",
                activebackground="#2563EB",
                command=lambda idx=i, record=row: show(idx, record)
            ).pack(fill="x", pady=2)

    # Show selected record
    def show(index, row):
        selected["index"] = index

        preview.config(
            text=f"""👤 {row[0]}

🎓 Section
{row[1]}

📚 Category
{row[2]}

⭐ Score
{row[3]}/{row[4]}"""
        )

    search.bind("<KeyRelease>", refresh)
    refresh()

    # Delete player record
    def delete_record():
        if selected["index"] is None:
            messagebox.showwarning(
                "Warning", "Please select a player first!"
            )
            return

        player = records[selected["index"]]

        if messagebox.askyesno(
            "Delete Record", "Delete %s's record?" % player[0]
        ):
            records.pop(selected["index"])

            try:
                with open(RESULT_FILE, "w", encoding="utf-8") as file:
                    for item in records:
                        file.write("|".join(item) + "\n")
            except OSError as e:
                messagebox.showerror(
                    "Save Error", "Unable to delete record:\n" + str(e)
                )
                return

            messagebox.showinfo("Success", "Record deleted successfully!")
            refresh_admin_dashboard()

    # Mouse wheel
    def wheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind_all("<MouseWheel>", wheel)

    # Bottom buttons
    bottom = Frame(root, bg="#07162D")
    bottom.pack(pady=12)

    Button(
        bottom, text="🗑 DELETE RECORD",
        bg="#DC2626", fg="white", relief="flat",
        width=18, font=("Arial", 10, "bold"),
        command=delete_record
    ).grid(row=0, column=0, padx=5, pady=5)

    Button(
        bottom, text="➕ ADD QUESTION",
        bg="#059669", fg="white", relief="flat",
        width=18, font=("Arial", 10, "bold"),
        command=add_question
    ).grid(row=0, column=1, padx=5, pady=5)

    Button(
        bottom, text="📚 QUESTION MANAGER",
        bg="#EA580C", fg="white", relief="flat",
        width=18, font=("Arial", 10, "bold"),
        command=delete_question
    ).grid(row=0, column=2, padx=5, pady=5)

    Button(
        bottom, text="🏠 MAIN MENU",
        bg="#475569", fg="white", relief="flat",
        width=18, font=("Arial", 10, "bold"),
        command=menu.main_menu
    ).grid(row=0, column=3, padx=5, pady=5)


# ==========================================
# ADD QUESTION
# ==========================================
def add_question():
    win = Toplevel(root)
    win.title("Add Question")
    win.geometry("470x570")
    win.config(bg="#0F172A")
    win.resizable(False, False)

    Label(
        win, text="➕ ADD QUESTION",
        bg="#0F172A", fg="white",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    Label(win, text="📚 Category", bg="#0F172A", fg="white").pack()

    category = StringVar(value="Computer")

    OptionMenu(
        win, category, "Computer", "Science", "Math", "General"
    ).pack()

    Label(
    win,
    text="❓ Question",
    bg="#0F172A",
    fg="white"
).pack(pady=(10, 0))
    question = Entry(win, width=45)
    question.pack()

    entries = []

    for letter in ["A", "B", "C", "D"]:
        Label(
            win, text="%s Choice" % letter,
            bg="#0F172A", fg="white"
        ).pack(pady=(8, 0))

        entry = Entry(win, width=45)
        entry.pack()
        entries.append(entry)

    Label(
        win, text="✅ Correct Answer",
        bg="#0F172A", fg="white"
    ).pack(pady=(10, 0))

    answer = StringVar(value="A")
    OptionMenu(win, answer, "A", "B", "C", "D").pack()

    def save():
        if not question.get().strip():
            messagebox.showwarning(
                "Warning", "Please enter a question!", parent=win
            )
            return

        if any("|" in entry.get() for entry in entries) or "|" in question.get():
            messagebox.showwarning(
                "Invalid Character",
                "Do not use the | character in questions or choices.",
                parent=win
            )
            return

        try:
            with open(QUESTION_FILE, "a", encoding="utf-8") as file:
                file.write("%s|%s|%s|%s|%s|%s|%s\n" % (
                    category.get(),
                    question.get().strip(),
                    entries[0].get().strip(),
                    entries[1].get().strip(),
                    entries[2].get().strip(),
                    entries[3].get().strip(),
                    answer.get()
                ))
        except OSError as e:
            messagebox.showerror(
                "Save Error", "Unable to save question:\n" + str(e),
                parent=win
            )
            return

        messagebox.showinfo(
            "Success", "Question Added Successfully!", parent=win
        )
        win.destroy()
        refresh_admin_dashboard()

    Button(
        win, text="💾 SAVE QUESTION",
        bg="#059669", fg="white", relief="flat",
        width=22, font=("Arial", 11, "bold"),
        command=save
    ).pack(pady=18)


# ==========================================
# QUESTION MANAGER
# ==========================================
def delete_question():
    win = Toplevel(root)
    win.title("Question Manager")
    win.geometry("780x560")
    win.config(bg="#0F172A")
    win.resizable(False, False)

    Label(
        win, text="📚 QUESTION MANAGER",
        bg="#0F172A", fg="white",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    top = Frame(win, bg="#0F172A")
    top.pack()

    Label(top, text="🔍 Search", bg="#0F172A", fg="white").grid(
        row=0, column=0, padx=5
    )

    search = Entry(top, width=24)
    search.grid(row=0, column=1)

    Label(top, text="📚 Category", bg="#0F172A", fg="white").grid(
        row=0, column=2, padx=10
    )

    cat = StringVar(value="All")

    OptionMenu(
        top, cat, "All", "Computer", "Science", "Math", "General"
    ).grid(row=0, column=3)

    main = Frame(win, bg="#0F172A")
    main.pack(pady=10)

    # Left: question list
    frame = Frame(main, bg="#111827")
    frame.grid(row=0, column=0, padx=8)

    scroll = Scrollbar(frame)

    listbox = Listbox(
        frame, width=48, height=18,
        bg="#111827", fg="white",
        selectbackground="#2563EB",
        yscrollcommand=scroll.set
    )

    scroll.config(command=listbox.yview)
    listbox.pack(side=LEFT)
    scroll.pack(side=RIGHT, fill=Y)

    # Right: preview
    preview = Label(
        main, text="Select a question",
        bg="#1F2937", fg="white",
        justify=LEFT, wraplength=240,
        width=34, height=18
    )
    preview.grid(row=0, column=1, padx=8)

    questions = []
    filtered = []

    # Load questions from the correct file
    def load():
        questions.clear()

        try:
            for line in read_lines_safely(QUESTION_FILE):
                p = line.strip().split("|")

                if len(p) == 7:
                    questions.append(p)
        except Exception as e:
            messagebox.showerror(
                "File Error",
                "Unable to load questions:\n" + str(e),
                parent=win
            )

    # Refresh list
    def refresh(*args):
        listbox.delete(0, END)
        filtered.clear()

        key = search.get().lower()

        for q in questions:
            if cat.get() != "All" and q[0] != cat.get():
                continue

            if key not in q[1].lower():
                continue

            filtered.append(q)
            listbox.insert(END, "[%s] %s" % (q[0], q[1][:35]))

    # Show question
    def show(event):
        if listbox.curselection() == ():
            return

        q = filtered[listbox.curselection()[0]]

        preview.config(
            text="""📚 Category
%s

❓ Question
%s

A. %s

B. %s

C. %s

D. %s

✅ Answer: %s""" % (
                q[0], q[1], q[2], q[3], q[4], q[5], q[6]
            )
        )

    # Delete question
    def remove():
        if listbox.curselection() == ():
            messagebox.showwarning(
                "Warning", "Select a question first!", parent=win
            )
            return

        q = filtered[listbox.curselection()[0]]

        if messagebox.askyesno("Delete Question", q[1], parent=win):
            questions.remove(q)

            try:
                with open(QUESTION_FILE, "w", encoding="utf-8") as file:
                    for item in questions:
                        file.write("|".join(item) + "\n")
            except OSError as e:
                messagebox.showerror(
                    "Save Error", "Unable to delete question:\n" + str(e),
                    parent=win
                )
                return

            messagebox.showinfo(
                "Success", "Question deleted successfully!", parent=win
            )

            win.destroy()
            refresh_admin_dashboard()

    load()
    refresh()

    search.bind("<KeyRelease>", refresh)
    cat.trace_add("write", refresh)
    listbox.bind("<<ListboxSelect>>", show)

    bottom = Frame(win, bg="#0F172A")
    bottom.pack(pady=10)

    Button(
        bottom, text="🗑 DELETE",
        bg="#DC2626", fg="white", relief="flat",
        width=18, font=("Arial", 10, "bold"),
        command=remove
    ).grid(row=0, column=0, padx=6)

    Button(
        bottom, text="❌ CLOSE",
        bg="#475569", fg="white", relief="flat",
        width=18, font=("Arial", 10, "bold"),
        command=win.destroy
    ).grid(row=0, column=1, padx=6)
