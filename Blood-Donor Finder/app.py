from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "donors.json"

def load_donors():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except:
            return []


def save_donors(donors):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(donors, f, indent=4)


# ---------- Routes ----------
@app.route("/")
def home():
    donors = load_donors()
    return render_template("index.html", total=len(donors))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        donors = load_donors()

        donor = {
            "id": int(datetime.now().timestamp()),
            "name": request.form.get("name", "").strip(),
            "blood_group": request.form.get("blood_group", "").strip().upper(),
            "city": request.form.get("city", "").strip().title(),
            "mobile": request.form.get("mobile", "").strip()
        }

        donors.append(donor)
        save_donors(donors)

        return redirect(url_for("donors_page"))

    return render_template("register.html")


@app.route("/find", methods=["GET", "POST"])
def find():
    if request.method == "POST":
        blood_group = request.form.get("blood_group", "").strip().upper()
        city = request.form.get("city", "").strip().title()

        donors = load_donors()

        results = []
        for d in donors:
            if d["blood_group"] == blood_group and d["city"] == city:
                results.append(d)

        return render_template("donors.html", donors=results, search=True)

    return render_template("find.html")


@app.route("/donors")
def donors_page():
    donors = load_donors()
    donors = list(reversed(donors))
    return render_template("donors.html", donors=donors, search=False)


if __name__ == "__main__":
    app.run(debug=True)