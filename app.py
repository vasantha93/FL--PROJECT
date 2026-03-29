from flask import Flask, render_template, jsonify
import random
import sqlite3

app = Flask(__name__)

# ---------- DATABASE FUNCTIONS ----------

def init_db():
    conn = sqlite3.connect("temperature.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS temperature_data(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        temperature REAL,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def save_temperature(temp):
    conn = sqlite3.connect("temperature.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO temperature_data (temperature) VALUES (?)",
        (temp,)
    )

    conn.commit()
    conn.close()


def get_total_points():
    conn = sqlite3.connect("temperature.db")
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM temperature_data")
    count = cursor.fetchone()[0]

    conn.close()
    return count


# ---------- FRONTEND ROUTES ----------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/home")
def home():
    return render_template("home.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/signup")
def signup():
    return render_template("signup.html")


@app.route("/help")
def help_page():
    return render_template("help.html")


# ---------- DATA API FOR GRAPH ----------

@app.route("/data")
def data():

    temperature = round(random.uniform(20, 40), 2)

    save_temperature(temperature)

    total_points = get_total_points()

    warming_rate = round(temperature / 100, 3)

    return jsonify({
        "temperature": temperature,
        "warming_rate": warming_rate,
        "total_points": total_points
    })


# ---------- RUN SERVER ----------

if __name__ == "__main__":
    init_db()
    app.run(debug=True)