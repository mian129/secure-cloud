from flask import Flask, render_template, request, redirect, session
from dotenv import load_dotenv
import os

from mapreduce import run_mapreduce

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# LOGIN ROUTE
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        admin_user = os.getenv("ADMIN_USERNAME")
        admin_pass = os.getenv("ADMIN_PASSWORD")

        if username == admin_user and password == admin_pass:
            session["admin"] = username
            return redirect("/dashboard")

        return "Invalid Credentials"

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "admin" not in session:
        return redirect("/")

    return render_template("dashboard.html")


# UPLOAD ROUTE
@app.route("/upload", methods=["GET", "POST"])
def upload():

    if "admin" not in session:
        return redirect("/")

    if request.method == "POST":

        file = request.files["logfile"]

        if file:

            filepath = os.path.join(UPLOAD_FOLDER, file.filename)

            file.save(filepath)

            with open(filepath, "r", encoding="utf-8") as f:
                lines = f.readlines()

            results = run_mapreduce(lines)

            return render_template(
                "dashboard.html",
                results=results
            )

    return render_template("upload.html")


# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)