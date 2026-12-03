from zoneinfo import available_timezones

from flask import Flask, jsonify, render_template

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/timezones")
def timezones():
    return jsonify(sorted(available_timezones()))

