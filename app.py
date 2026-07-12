"""
אתר גיליון ציונים - Flask
המידע נטען דינמית מקובץ JSON חיצוני (data/students.json)
"""
from flask import Flask, render_template, abort
import json
import os

app = Flask(__name__)

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "students.json")


def load_students():
    """טוען את רשימת התלמידים מקובץ ה-JSON בכל בקשה, כך שהמידע נשאר דינמי."""
    with open(DATA_PATH, encoding="utf-8") as f:
        return json.load(f)


@app.route("/")
def index():
    students = load_students()
    class_avg = round(sum(s["avg"] for s in students) / len(students), 1)
    return render_template("index.html", students=students, class_avg=class_avg)


@app.route("/student/<tz>")
def student_detail(tz):
    students = load_students()
    student = next((s for s in students if str(s["tz"]) == str(tz)), None)
    if student is None:
        abort(404)
    return render_template("student.html", student=student)


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
