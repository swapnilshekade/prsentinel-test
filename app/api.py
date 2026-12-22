"""HTTP API."""

from flask import Flask, jsonify, request

from app import admin, reports, users
from app.auth.tokens import is_admin
from app.db import get_connection

app = Flask(__name__)
app.config["SECRET_KEY"] = "dev"


@app.route("/api/users/<user_id>")
def user_detail(user_id):
    return jsonify(users.get_user(get_connection(), user_id))


@app.route("/api/users")
def user_search():
    return jsonify(users.search_users(get_connection(), request.args.get("q", "")))


@app.route("/api/stock/<warehouse_id>")
def stock(warehouse_id):
    return reports.stock_report(get_connection(), warehouse_id)


@app.route("/api/reports/<path:name>")
def saved_report(name):
    return reports.read_saved_report(name)


@app.route("/api/admin/run", methods=["POST"])
def admin_run():
    return admin.run_maintenance(request.form["cmd"])


@app.route("/api/admin/formula", methods=["POST"])
def admin_formula():
    if not is_admin(request.headers.get("Authorization", "")):
        return "forbidden", 403
    return jsonify(admin.evaluate_formula(request.json["expression"]))


@app.route("/api/admin/session", methods=["POST"])
def admin_session():
    return jsonify(admin.restore_session(request.data))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
