from flask import Flask, request, redirect, render_template
from datetime import datetime
import os

app = Flask(__name__)
FILE = "entries.txt"

def read_entries():
    if not os.path.exists(FILE):
        return []
    out = []
    with open(FILE, "r", encoding="utf-8") as f:
        block = []
        for line in f:
            if line.strip() == "---":
                if len(block) == 3:
                    out.append(tuple(block))
                block = []
            else:
                block.append(line.rstrip("\n"))
        if len(block) == 3:
            out.append(tuple(block))
    return out

@app.route("/")
def index():
    items = read_entries()
    items.reverse()
    return render_template("index.html", items=items)

@app.route("/sign", methods=["POST"])
def sign():
    n = (request.form.get("name") or "").strip()
    txt = (request.form.get("text") or "").strip()
    if not n or not txt:
        return redirect("/")
    t = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(FILE, "a", encoding="utf-8") as f:
        f.write(n + "\n")
        f.write(t + "\n")
        f.write(txt.replace("\n", " ") + "\n")
        f.write("---\n")
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
    