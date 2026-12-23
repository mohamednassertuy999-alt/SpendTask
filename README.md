# Expense & Task Tracker
#### Video Demo:  <URL HERE>
#### Description:
Expense & Task Tracker is a web-based personal productivity and budgeting application built for the CS50x Final Project using Python, Flask, SQLite (via the CS50 SQL library), HTML, and CSS. Many students and individuals struggle to keep track of both daily action items and small recurring expenses across separate notes or spreadsheets. This project brings both workflows into a single, clean dashboard where users can add tasks, toggle their completion status, delete completed or outdated entries, record categorized expenses, and monitor overall spending alongside task completion progress.

### Architecture and Files
- `app.py`: Initializes the Flask application, configures SQLite persistence (`project.db`), automatically creates the `expenses` and `tasks` tables if they do not exist, and defines routes for rendering the dashboard (`/`) as well as adding, toggling, and deleting tasks and expenses.
- `templates/layout.html`: Defines the shared RTL page structure, header banner, flash notification container, and stylesheet linkage.
- `templates/index.html`: Renders the summary cards (total expenses and task completion percentage), task creation and toggle/delete controls, and expense entry/listing forms.
- `static/styles.css`: Provides responsive grid layout, card styling, form controls, and visual states for completed tasks.
- `README.md`: Documents the project purpose, file responsibilities, database schema, and design choices.

### Database Schema
The application uses two SQLite tables inside `project.db`:
- `tasks`: stores `id`, `title`, and `done` (integer flag representing incomplete `0` or completed `1`).
- `expenses`: stores `id`, `title`, `amount`, `category`, and `created_at` timestamp.

### Design Choices
I chose a server-rendered Flask + SQLite architecture rather than a heavy client-side framework so that data validation, persistence, and routing remain transparent and directly aligned with CS50x web development lessons. Automatic table creation on startup reduces setup friction during local demos, while keeping the UI focused on core CRUD actions makes the workflow fast to inspect in a short video demo.

### Author
- **Name:** Mohamed Nasser Abdelhalim Emam El-Sennawi
- **GitHub:** mohamednassertuy999-alt
- **edX:** mohamednassertuy999
- **Location:**  Sharqia, Egypt
- **Recording Date:** December 23, 2026
- **Project Title:** SpendTask
- https://youtu.be/OQpHzI25oNo





