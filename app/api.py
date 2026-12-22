"""HTTP API."""

from functools import wraps

from flask import Flask, abort, jsonify, request

from app import admin, reports, users
from app.auth.tokens import is_admin
from app.config import SECRET_KEY
from app.db import get_connection

app = Flask(__name__)
app.config["SECRET_KEY"] = SECRET_KEY


def admin_only(view):
    """Allow the view only for admin session tokens."""
    @wraps(view)
    def wrapper(*args, **kwargs):
        token = request.headers.get("Authorization", "").removeprefix("Bearer ")
        if not is_admin(token):
            abort(403)
        return view(*args, **kwargs)
    return wrapper


@app.route("/api/users/<int:user_id>")
def user_detail(user_id):
    return jsonify(users.get_user(get_connection(), user_id))


@app.route("/api/users")
def user_search():
    return jsonify(users.search_users(get_connection(), request.args.get("q", "")))


@app.route("/api/stock/<int:warehouse_id>")
def stock(warehouse_id):
    return reports.stock_report(get_connection(), warehouse_id)


@app.route("/api/reports/<name>")
def saved_report(name):
    try:
        return reports.read_saved_report(name)
    except ValueError:
        abort(400)


@app.route("/api/admin/maintenance", methods=["POST"])
@admin_only
def admin_maintenance():
    admin.run_maintenance(get_connection(), request.json["task"])
    return "", 204


@app.route("/api/admin/formula", methods=["POST"])
@admin_only
def admin_formula():
    return jsonify(admin.evaluate_formula(request.json["expression"], float(request.json["cost"])))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
