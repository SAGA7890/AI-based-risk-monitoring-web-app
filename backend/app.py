from flask import Flask, request, jsonify, g
import sqlite3
import datetime
import jwt
from functools import wraps
from flask_cors import CORS


app = Flask(__name__)
CORS(app)

# ================= CONFIG =================
DB_NAME = "users.db"
SECRET_KEY = "f79354ff8c25da12f5fd67d8f387137ca0b0902cf397c5e80448e552324cee7f"

# ================= DATABASE =================
def get_db():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            action TEXT,
            ip TEXT,
            time TEXT,
            risk INTEGER
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ================= JWT =================
def create_token(username):
    payload = {
        "username": username,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth = request.headers.get("Authorization")
        if not auth:
            return jsonify({"message": "Token missing"}), 403
        try:
            token = auth.split(" ")[1]
            payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
            g.user = payload["username"]
        except:
            return jsonify({"message": "Invalid or expired token"}), 403
        return f(*args, **kwargs)
    return decorated

# ================= RISK ENGINE =================
def calculate_risk(action_count, login_time, new_ip):
    risk = 0
    if action_count > 10:
        risk += 40
    if new_ip:
        risk += 30
    if login_time.hour < 6 or login_time.hour > 22:
        risk += 20
    return risk

# ================= ROUTES =================
@app.route("/")
def home():
    return "AI-Based Secure Risk Monitoring Backend Running"

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    if data.get("username") == "admin" and data.get("password") == "admin123":
        token = create_token("admin")
        return jsonify({"token": token})
    return jsonify({"message": "Invalid credentials"}), 401

@app.route("/log", methods=["POST"])
@token_required
def log_activity():
    data = request.json
    username = g.user
    action = data.get("action", "unknown")
    action_count = data.get("action_count", 1)
    new_ip = data.get("new_ip", False)

    ip = request.remote_addr
    time_now = datetime.datetime.now()
    risk = calculate_risk(action_count, time_now, new_ip)

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO logs (username, action, ip, time, risk) VALUES (?, ?, ?, ?, ?)",
        (username, action, ip, time_now.strftime("%Y-%m-%d %H:%M:%S"), risk)
    )
    conn.commit()
    conn.close()

    level = "LOW"
    if risk >= 60:
        level = "HIGH"
    elif risk >= 30:
        level = "MEDIUM"

    return jsonify({"risk_score": risk, "risk_level": level})

@app.route("/logs", methods=["GET"])
@token_required
def view_logs():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM logs ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return jsonify(rows)

# ================= RUN =================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
