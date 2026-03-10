
0
from flask import Flask, render_template, request, redirect, session
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = "sleepcyclekey"   # required for session

# -------------------------------
# PAGE 1 : Welcome
# -------------------------------
@app.route("/")
def index():
    return render_template("index.html")

# -------------------------------
# PAGE 2 : Input page
# -------------------------------
@app.route("/input", methods=["GET", "POST"])
def input_page():
    if request.method == "POST":
        session["sleep_time"] = request.form["sleep_time"]
        session["wake_time"] = request.form["wake_time"]
        return redirect("/tracking")
    return render_template("input.html")

# -------------------------------
# PAGE 3 : Tracking (Simulation)
# -------------------------------
@app.route("/tracking")
def tracking():
    return render_template("tracking.html")

# -------------------------------
# PAGE 4 : Analysis
# -------------------------------
@app.route("/analysis")
def analysis():
    sleep_time = session.get("sleep_time")
    wake_time = session.get("wake_time")

    fmt = "%H:%M"
    st = datetime.strptime(sleep_time, fmt)
    wt = datetime.strptime(wake_time, fmt)

    if wt < st:
        wt += timedelta(days=1)

    total_minutes = (wt - st).seconds // 60
    cycles = total_minutes // 90

    session["cycles"] = cycles
    return render_template("analysis.html", cycles=cycles)

# -------------------------------
# PAGE 5 : Smart Alarm
# -------------------------------
@app.route("/alarm")
def alarm():
    return render_template("alarm.html")
... 
... # -------------------------------
... # PAGE 6 : Report
... # -------------------------------
@app.route("/report")
def report():
    cycles = session.get("cycles", 0)
    sleep_hours = round((cycles * 90) / 60, 1)

    return render_template(
        "report.html",
        cycles=cycles,
        sleep_hours=sleep_hours
    )
@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
     session["feedback"] = request.form["feel"]
     return redirect("/finish")
    return render_template("feedback.html")
... 
... # -------------------------------
... # Finish
... # -------------------------------
@app.route("/finish")
def finish():
  return "<h2>Thank you! Sleep data recorded successfully.</h2>"
... 
... # -------------------------------
... # Run App
... # -------------------------------
if __name__ == "__main__":
  app.run(debug=True)