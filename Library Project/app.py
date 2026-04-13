from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "library_secret_key"

# ---------- DB CONNECTION ----------
def get_db():
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_MYSQL_PASSWORD",
        database="library_db"
    )
    
    
# ---------- LOGIN ----------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        con = get_db()
        cur = con.cursor()
        cur.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, password)
        )
        user = cur.fetchone()
        con.close()

        if user:
            session["user"] = username
            return redirect("/dashboard")
        else:
            return "Invalid Login"

    return render_template("login.html")

# ---------- DASHBOARD ----------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")

    con = get_db()
    cur = con.cursor()
    cur.execute("SELECT * FROM books")
    books = cur.fetchall()
    con.close()

    return render_template("index.html", books=books)

# ---------- ADD BOOK ----------
@app.route("/add", methods=["POST"])
def add_book():
    if "user" not in session:
        return redirect("/")

    name = request.form["name"]
    author = request.form["author"]
    quantity = request.form["quantity"]

    con = get_db()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO books (name, author, quantity) VALUES (%s,%s,%s)",
        (name, author, quantity)
    )
    con.commit()
    con.close()

    return redirect("/dashboard")

# ---------- ISSUE ----------
@app.route("/issue/<int:id>")
def issue(id):
    con = get_db()
    cur = con.cursor()
    cur.execute("""
        UPDATE books
        SET quantity = quantity - 1,
            issue_count = issue_count + 1
        WHERE id=%s AND quantity > 0
    """, (id,))
    con.commit()
    con.close()
    return redirect("/dashboard")

# ---------- RETURN ----------
@app.route("/return/<int:id>")
def return_book(id):
    con = get_db()
    cur = con.cursor()
    cur.execute(
        "UPDATE books SET quantity = quantity + 1 WHERE id=%s",
        (id,)
    )
    con.commit()
    con.close()
    return redirect("/dashboard")

if __name__ == "__main__":
    app.run(debug=True)
