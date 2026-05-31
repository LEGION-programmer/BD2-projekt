from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

PASSWORD = "bd2026"

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        if request.form["password"] != PASSWORD:
            return "Bledne haslo"

        username = request.form["username"]
        event_id = request.form["event_id"]

        conn = mysql.connector.connect(
            host="mysql",
            user="root",
            password="root123",
            database="events_db"
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO registrations
            (username,event_id)
            VALUES (%s,%s)
            """,
            (username,event_id)
        )

        conn.commit()

        cursor.close()
        conn.close()

        return "Zapisano"

    return render_template("index.html")

app.run(host="0.0.0.0", port=5000)