from flask import Flask, render_template
from parser import parse_log_file
from detector import detect_threats
from database import init_db, save_threat, get_all_threats

app = Flask(__name__, template_folder="../templates")


@app.route("/")
def dashboard():
    init_db()

    parsed_logs = parse_log_file("logs/sample.log")
    threats = detect_threats(parsed_logs)

    existing = get_all_threats()

    if not existing:
        for threat in threats:
            save_threat(threat)

    final_threats = get_all_threats()

    return render_template(
        "dashboard.html",
        threats=final_threats
    )


if __name__ == "__main__":
    app.run(debug=True)