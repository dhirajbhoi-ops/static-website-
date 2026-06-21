from flask import Flask, render_template, request, redirect
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    host="localhost",
    database="studentdb",
    user="postgres",
    password="python@555"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():

    name = request.form["name"]
    email = request.form["email"]
    dob = request.form["dob"]

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO students(name,email,dob)
        VALUES(%s,%s,%s)
        """,
        (name,email,dob)
    )

    conn.commit()
    cur.close()

    return redirect("/students")

@app.route("/students")
def students():

    cur = conn.cursor()

    cur.execute("SELECT * FROM students")

    data = cur.fetchall()

    cur.close()

    return render_template(
        "students.html",
        students=data
    )

if __name__ == "__main__":
    app.run(debug=True)