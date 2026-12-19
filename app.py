
from flask import Flask, render_template, request

app = Flask(__name__)

students = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register():
    name = request.form.get("name")
    email = request.form.get("email")
    phone = request.form.get("phone")
    course = request.form.get("course")

    student = {
        "name": name,
        "email": email,
        "phone": phone,
        "course": course
    }

    students.append(student)

    return f"""
    <h2>Registration Successful!</h2>
    <p>Welcome, {name}!</p>
    <a href="/">Register Another Student</a>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
