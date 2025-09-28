import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import random
import string

class FeedbackSystemApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Opinion Hub - Student Insights for a Better Future")
        self.root.geometry("1000x700")
        self.root.config(bg="#f0f8ff")

        self.conn = sqlite3.connect("feedback_system.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS feedback (
                                year TEXT, semester TEXT, course TEXT, instructor TEXT,
                                q1 TEXT, q2 TEXT, q3 TEXT, q4 TEXT, q5 TEXT,
                                q6 TEXT, q7 TEXT, q8 TEXT, q9 TEXT, q10 TEXT, suggestions TEXT)''')
        self.conn.commit()

        self.main_menu()

    def main_menu(self):
        self.clear_window()
        self.root.configure(bg="#f0f8ff")

        title = tk.Label(self.root, text="✨ Opinion Hub ✨", font=("Helvetica", 32, "bold"),
                         fg="#004080", bg="#f0f8ff")
        subtitle = tk.Label(self.root, text="Student Insights for a Better Future", font=("Arial", 18),
                            fg="#0059b3", bg="#f0f8ff")

        title.pack(pady=20)
        subtitle.pack(pady=5)

        btn_student = tk.Button(self.root, text="Login as Student", font=("Arial", 16, "bold"),
                                bg="#007acc", fg="white", width=25, command=self.show_login_student)
        btn_admin = tk.Button(self.root, text="Login as Admin", font=("Arial", 16, "bold"),
                              bg="#28a745", fg="white", width=25, command=self.show_login_admin)

        btn_student.pack(pady=20)
        btn_admin.pack(pady=10)

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def generate_captcha(self):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=4))

    def show_login_student(self):
        self.show_login(role="student")

    def show_login_admin(self):
        self.show_login(role="admin")

    def show_login(self, role):
        self.clear_window()
        self.captcha_text = self.generate_captcha()
        self.login_role = role

        title = tk.Label(self.root, text="Login - " + role.capitalize(), font=("Arial", 24, "bold"), bg="#f0f8ff", fg="#004d99")
        title.pack(pady=10)

        frame = tk.Frame(self.root, bg="white", bd=2, relief="groove", padx=20, pady=20)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="Username", font=("Arial", 14), bg="white").grid(row=0, column=0, pady=5, sticky="w")
        self.username_entry = tk.Entry(frame, font=("Arial", 14))
        self.username_entry.grid(row=0, column=1, pady=5)

        tk.Label(frame, text="Password", font=("Arial", 14), bg="white").grid(row=1, column=0, pady=5, sticky="w")
        self.password_entry = tk.Entry(frame, font=("Arial", 14), show="*")
        self.password_entry.grid(row=1, column=1, pady=5)

        tk.Label(frame, text="Captcha", font=("Arial", 14), bg="white").grid(row=2, column=0, pady=5, sticky="w")
        self.captcha_label = tk.Label(frame, text=self.captcha_text, font=("Arial", 16, "bold"), fg="red", bg="white")
        self.captcha_label.grid(row=2, column=1)

        tk.Label(frame, text="Enter Captcha", font=("Arial", 14), bg="white").grid(row=3, column=0, pady=5, sticky="w")
        self.captcha_entry = tk.Entry(frame, font=("Arial", 14))
        self.captcha_entry.grid(row=3, column=1, pady=5)

        login_btn = tk.Button(frame, text="Login", font=("Arial", 14, "bold"), bg="#007acc", fg="white",
                              command=self.login_action)
        login_btn.grid(row=4, columnspan=2, pady=15)

        tk.Button(self.root, text="Back", command=self.main_menu, bg="#ffc107", font=("Arial", 12)).pack(pady=10)

    def login_action(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        captcha_input = self.captcha_entry.get()

        valid_students = [("student1", "student@123")]
        valid_admins = [("admin1", "admin@123")]

        if captcha_input != self.captcha_text:
            messagebox.showerror("Error", "Incorrect captcha.")
            self.captcha_text = self.generate_captcha()
            self.captcha_label.config(text=self.captcha_text)
            return

        if self.login_role == "student" and (username, password) in valid_students:
            messagebox.showinfo("Success", "Student login successful.")
            self.show_pre_feedback_form()
        elif self.login_role == "admin" and (username, password) in valid_admins:
            messagebox.showinfo("Success", "Admin login successful.")
            self.show_admin_dashboard()
        else:
            messagebox.showerror("Error", "Invalid credentials.")
            self.captcha_text = self.generate_captcha()
            self.captcha_label.config(text=self.captcha_text)

    def show_pre_feedback_form(self):
        self.clear_window()
        tk.Label(self.root, text="Select Details Before Feedback", font=("Arial", 24, "bold"), bg="#f0f8ff").pack(pady=20)

        frame = tk.Frame(self.root, bg="white", padx=10, pady=10)
        frame.pack()

        labels = ["Year", "Semester", "Course", "Instructor"]
        values = [
            ["First", "Second", "Third", "Fourth"],
            ["1", "2"],
            ["Compiler Design", "Computer Network", "Machine Learning", "IoT", "ESD", "Competitive Programming"],
            ["D.B. Parase", "P.V. Teli", "S.M. Gungewale", "P.S. Pandhare", "J.I. Nandalwar", "R.M. Pawar"]
        ]

        self.dropdown_vars = []

        for i in range(4):
            tk.Label(frame, text=labels[i], font=("Arial", 12), bg="white").grid(row=i, column=0, sticky="w", pady=5)
            var = tk.StringVar()
            cb = ttk.Combobox(frame, textvariable=var, values=values[i], font=("Arial", 12))
            cb.grid(row=i, column=1, pady=5)
            self.dropdown_vars.append(var)

        tk.Button(frame, text="Next", font=("Arial", 14), bg="#007acc", fg="white",
                  command=self.show_feedback_questions).grid(row=5, columnspan=2, pady=15)

        tk.Button(self.root, text="Back", font=("Arial", 12), command=self.main_menu, bg="#ffc107").pack(pady=5)

    def show_feedback_questions(self):
        if not all(var.get() for var in self.dropdown_vars):
            messagebox.showerror("Error", "Please select all details before proceeding.")
            return

        self.clear_window()
        tk.Label(self.root, text="Submit Feedback", font=("Arial", 24, "bold"), bg="#f0f8ff").pack(pady=20)

        frame = tk.Frame(self.root, bg="white", padx=10, pady=10)
        frame.pack()

        self.answers = []
        questions = [
            "1) The faculty explains concepts clearly.",
            "2) The faculty engages students during lectures.",
            "3) The course content is relevant and up-to-date.",
            "4) Rate the overall experience of the course.",
            "5) The course was challenging and intellectually stimulating.",
            "6) The assignments and exams were fair and relevant.",
            "7) The teaching materials were useful.",
            "8) The faculty was available for help.",
            "9) The course delivery method was effective.",
            "10) How satisfied are you with the course overall?"
        ]

        for i, q in enumerate(questions):
            tk.Label(frame, text=q, font=("Arial", 11), bg="white").grid(row=i, column=0, sticky="w", pady=2)
            var = tk.StringVar()
            cb = ttk.Combobox(frame, textvariable=var, values=["Excellent", "Very Good", "Good", "Average"], font=("Arial", 11))
            cb.grid(row=i, column=1, pady=2)
            self.answers.append(var)

        tk.Label(frame, text="Suggestions:", font=("Arial", 12), bg="white").grid(row=10, column=0, pady=5, sticky="nw")
        self.suggestions_text = tk.Text(frame, height=3, width=30)
        self.suggestions_text.grid(row=10, column=1, pady=5)

        tk.Button(frame, text="Submit Feedback", font=("Arial", 14), bg="#28a745", fg="white",
                  command=self.submit_feedback).grid(row=11, columnspan=2, pady=10)

        tk.Button(self.root, text="Back", font=("Arial", 12), command=self.show_pre_feedback_form, bg="#ffc107").pack(pady=5)

    def submit_feedback(self):
        data = [var.get() for var in self.dropdown_vars]
        answers = [var.get() for var in self.answers]
        suggestions = self.suggestions_text.get("1.0", "end").strip()

        if not all(data + answers):
            messagebox.showerror("Error", "All fields must be filled.")
            return

        self.cursor.execute("""INSERT INTO feedback VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                            (*data, *answers, suggestions))
        self.conn.commit()
        messagebox.showinfo("Success", "Feedback submitted successfully!")
        self.main_menu()

    def show_admin_dashboard(self):
        self.clear_window()
        tk.Label(self.root, text="Admin Dashboard", font=("Arial", 24, "bold"), bg="#f0f8ff").pack(pady=20)

        tk.Button(self.root, text="View Feedbacks", font=("Arial", 14), bg="#007acc", fg="white",
                  command=self.view_feedbacks).pack(pady=10)
        tk.Button(self.root, text="Faculty Report", font=("Arial", 14), bg="#6c757d", fg="white",
                  command=self.admin_report).pack(pady=10)
        tk.Button(self.root, text="Logout", font=("Arial", 14), bg="#dc3545", fg="white",
                  command=self.main_menu).pack(pady=20)

    def view_feedbacks(self):
        self.clear_window()
        tk.Label(self.root, text="Submitted Feedbacks", font=("Arial", 20, "bold"), bg="#f0f8ff").pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack(fill="both", expand=True)

        columns = ["Year", "Semester", "Course", "Instructor", "Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10", "Suggestions"]
        tree = ttk.Treeview(frame, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=100, anchor="center")
        tree.pack(fill="both", expand=True)

        rows = self.cursor.execute("SELECT * FROM feedback").fetchall()
        for row in rows:
            tree.insert("", "end", values=row)

        tk.Button(self.root, text="Back", font=("Arial", 12), bg="#ffc107", command=self.show_admin_dashboard).pack(pady=10)

    def admin_report(self):
        self.clear_window()
        tk.Label(self.root, text="Feedback Report (Averages)", font=("Arial", 20, "bold"), bg="#f0f8ff").pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack(fill="both", expand=True)

        columns = ["Instructor", "Course"] + [f"Q{i}" for i in range(1, 11)]
        tree = ttk.Treeview(frame, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=80, anchor="center")
        tree.pack(fill="both", expand=True)

        data = {}
        rows = self.cursor.execute("SELECT instructor, course, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10 FROM feedback").fetchall()
        for row in rows:
            key = (row[0], row[1])
            scores = [self.rating_to_score(val) for val in row[2:]]
            if key not in data:
                data[key] = []
            data[key].append(scores)

        for (instructor, course), feedbacks in data.items():
            averages = [round(sum(vals)/len(vals), 2) for vals in zip(*feedbacks)]
            tree.insert("", "end", values=(instructor, course, *averages))

        tk.Button(self.root, text="Back", font=("Arial", 12), bg="#ffc107", command=self.show_admin_dashboard).pack(pady=10)

    def rating_to_score(self, text):
        return {"Excellent": 4, "Very Good": 3, "Good": 2, "Average": 1}.get(text, 0)


if __name__ == "__main__":
    root = tk.Tk()
    app = FeedbackSystemApp(root)
    root.mainloop()
