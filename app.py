
from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
import json, os, datetime, csv

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-me-please")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "config.json")
MSG_PATH = os.path.join(BASE_DIR, "data", "messages.csv")

def load_config():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_message(data):
    write_header = not os.path.exists(MSG_PATH)
    with open(MSG_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp","name","email","subject","message"])
        if write_header:
            writer.writeheader()
        writer.writerow({
            "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
            "name": data.get("name",""),
            "email": data.get("email",""),
            "subject": data.get("subject",""),
            "message": data.get("message",""),
        })

@app.context_processor
def inject_now():
    return {"year": datetime.datetime.now().year}

@app.route("/")
def home():
    cfg = load_config()
    return render_template("index.html", cfg=cfg)

@app.route("/projects")
def projects():
    cfg = load_config()
    return render_template("projects.html", cfg=cfg)

@app.route("/certifications")
def certifications():
    cfg = load_config()
    return render_template("certifications.html", cfg=cfg)

@app.route("/achievements")
def achievements():
    cfg = load_config()
    return render_template("achievements.html", cfg=cfg)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    cfg = load_config()
    if request.method == "POST":
        save_message(request.form)
        flash("Thanks! Your message has been received.", "success")
        return redirect(url_for("contact"))
    return render_template("contact.html", cfg=cfg)

@app.route("/resume")
def resume():
    cfg = load_config()
    resume_path = cfg.get("resume_file", "")
    if resume_path and os.path.exists(os.path.join(BASE_DIR, resume_path)):
        directory, filename = os.path.split(resume_path)
        return send_from_directory(directory, filename)
    flash("Resume not found.", "error")
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
