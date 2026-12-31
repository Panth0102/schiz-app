from flask import Flask, request, render_template, redirect
import mysql.connector

app = Flask(
    __name__,
    template_folder="../FrontEnd",   
    static_folder="../FrontEnd"      
)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root@123",
    database="schizophrenia_app"
)

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        cursor = db.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, password)
        )
        user = cursor.fetchone()
        if user:
            print("Login successful, redirecting...")
            return redirect("/dashboard")
        else:
            message = "Invalid credentials"
    return render_template("index.html", message=message)

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/journal", methods=["GET", "POST"])
def journal():
    if request.method == "POST":
        entry = request.form["entry"]
        return "Journal entry saved!"
    return render_template("journal.html")

@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")

@app.route("/questionnaire", methods=["GET", "POST"])
def questionnaire():
    if request.method == "POST":
        answers = request.form
        return "Risk assessment submitted!"
    return render_template("questionnaire.html")