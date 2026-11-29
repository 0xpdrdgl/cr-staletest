"""Flask application with critical reachable vulnerabilities."""
import sqlite3
from flask import Flask, request

app = Flask(__name__)

@app.route("/user")
def get_user():
    username = request.args.get("username", "")
    conn = sqlite3.connect("app.db")
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    return str(conn.execute(query).fetchall())

@app.route("/run")
def run_command():
    code = request.args.get("code", "")
    return str(eval(code))
