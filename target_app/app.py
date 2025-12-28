from flask import Flask, request, render_template_string
from markupsafe import escape
import sqlite3
from datetime import datetime

app = Flask(__name__)

# =====================
# DATABASE
# =====================
def get_db():
    return sqlite3.connect("users.db")

# =====================
# SECURITY LOGGING
# =====================
def log_attack(endpoint, payload):
    with open("security.log", "a") as f:
        f.write(f"[{datetime.now()}] {endpoint} | Payload: {payload}\n")

# =====================
# ROUTES
# =====================
@app.route("/")
def home():
    return "<h2>Security Lab Web App</h2><a href='/login'>Login</a> | <a href='/search'>Search</a> | <a href='/comment'>Comment</a>"

# ---------------------
# LOGIN (SQLi FIXED)
# ---------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]

        conn = get_db()
        cursor = conn.cursor()

        query = "SELECT * FROM users WHERE username=? AND password=?"
        cursor.execute(query, (user, pwd))
        result = cursor.fetchone()

        if result:
            return "<h3>Login Success</h3>"
        else:
            return "<h3>Login Failed</h3>"

    return """
    <form method="post">
        Username: <input name="username"><br>
        Password: <input name="password"><br>
        <button>Login</button>
    </form>
    """

# ---------------------
# SEARCH (XSS FIXED)
# ---------------------
@app.route("/search")
def search():
    q = request.args.get("q", "")

    if "<" in q or "script" in q.lower():
        log_attack("/search", q)

    safe_q = escape(q)
    return render_template_string(f"<h3>Search Result for: {safe_q}</h3>")

# ---------------------
# COMMENT (STORED XSS FIXED)
# ---------------------
comments = []

@app.route("/comment", methods=["GET", "POST"])
def comment():
    if request.method == "POST":
        raw_comment = request.form["comment"]

        if "<" in raw_comment or "script" in raw_comment.lower():
            log_attack("/comment", raw_comment)

        safe_comment = escape(raw_comment)
        comments.append(safe_comment)

    output = "<br>".join(comments)
    return f"""
    <form method="post">
        Comment: <input name="comment">
        <button>Submit</button>
    </form>
    <h3>Comments:</h3>
    {output}
    """

# =====================
# RUN APP
# =====================
if __name__ == "__main__":
    app.run(debug=True)