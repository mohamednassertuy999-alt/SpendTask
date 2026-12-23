import os
from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "spendtask-secret-key")

db = SQL("sqlite:///project.db")


def init_db():
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL DEFAULT 0,
            category TEXT NOT NULL DEFAULT 'عام',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )


init_db()


@app.route("/")
def index():
    tasks = db.execute("SELECT id, title, done FROM tasks ORDER BY id DESC")
    expenses = db.execute(
        "SELECT id, title, amount, category, created_at FROM expenses ORDER BY id DESC"
    )

    total_tasks = len(tasks)
    completed_tasks = sum(1 for t in tasks if t["done"] == 1)
    completion_pct = int((completed_tasks / total_tasks) * 100) if total_tasks else 0

    total_expenses = sum(float(e["amount"] or 0) for e in expenses)

    return render_template(
        "index.html",
        tasks=tasks,
        expenses=expenses,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        completion_pct=completion_pct,
        total_expenses=total_expenses,
    )


@app.route("/add-full-task", methods=["POST"])
def add_full_task():
    task_title = request.form.get("task_title", "").strip()
    expense_title = request.form.get("expense_title", "").strip()
    category = request.form.get("category", "").strip() or "عام"
    amount_raw = request.form.get("amount", "").strip()

    if not task_title and not expense_title:
        flash("اكتب اسم المهمة أو التفاصيل أولًا.")
        return redirect("/")

    if task_title:
        db.execute("INSERT INTO tasks (title, done) VALUES (?, 0)", task_title)

    if expense_title or amount_raw:
        try:
            amount = float(amount_raw) if amount_raw else 0.0
        except ValueError:
            amount = 0.0

        label = expense_title or "تفاصيل"
        full_label = f"{task_title} — {label}" if task_title else label
        db.execute(
            "INSERT INTO expenses (title, amount, category) VALUES (?, ?, ?)",
            full_label,
            amount,
            category,
        )

    flash("تمت إضافة المهمة وتفاصيلها بنجاح.")
    return redirect("/")


@app.route("/toggle-task/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    rows = db.execute("SELECT done FROM tasks WHERE id = ?", task_id)
    if rows:
        new_done = 0 if rows[0]["done"] == 1 else 1
        db.execute("UPDATE tasks SET done = ? WHERE id = ?", new_done, task_id)
    return redirect("/")


@app.route("/delete-task/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    db.execute("DELETE FROM tasks WHERE id = ?", task_id)
    return redirect("/")


@app.route("/delete-expense/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):
    db.execute("DELETE FROM expenses WHERE id = ?", expense_id)
    return redirect("/")
