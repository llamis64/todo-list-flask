from flask import Flask, render_template, request, redirect, url_for
import json, os, datetime

app = Flask(__name__)
TASKS_FILE = "tasks.json"

# تحميل المهام
def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            tasks = json.load(f)
            # تحويل النصوص القديمة إلى dict
            if tasks and isinstance(tasks[0], str):
                tasks = [{"title": t, "done": False, "date": ""} for t in tasks]
            return tasks
    return []

# حفظ المهام
def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)

@app.route("/", methods=["GET"])
def index():
    tasks = load_tasks()
    query = request.args.get("q", "")
    if query:
        tasks = [t for t in tasks if query.lower() in (t["title"] if isinstance(t, dict) else t).lower()]
    return render_template("index.html", tasks=tasks, query=query)

@app.route("/add", methods=["POST"])
def add():
    tasks = load_tasks()
    title = request.form.get("title")
    if title:
        tasks.append({
            "title": title,
            "done": False,
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        save_tasks(tasks)
    return redirect(url_for("index"))

@app.route("/done/<int:task_id>", methods=["POST"])
def done(task_id):
    tasks = load_tasks()
    if 0 <= task_id < len(tasks):
        tasks[task_id]["done"] = True
        save_tasks(tasks)
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    tasks = load_tasks()
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
        save_tasks(tasks)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
