from flask import Flask, request, redirect, render_template
from datetime import datetime
import os

app = Flask(__name__)
FILE = "posts.csv"

def read_posts():
    if not os.path.exists(FILE):
        return []
    out = []
    with open(FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            parts = line.split(",", 2)
            if len(parts) == 3:
                t, n, txt = parts
                out.append((t, n, txt))
    return out

@app.route("/")
def index():
    items = read_posts()
    items.reverse()
    return render_template("index.html", items=items)

@app.route("/sign", methods=["POST"])
def sign():
    n = (request.form.get("name") or "").strip().replace(",", " ")
    txt = (request.form.get("text") or "").strip().replace("\n", " ").replace(",", " ")
    if not n or not txt:
        return redirect("/")
    t = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(FILE, "a", encoding="utf-8") as f:
        f.write(f"{t},{n},{txt}\n")
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)