from flask import Blueprint, render_template, redirect, url_for, session, flash, jsonify, request
from utils import login_required

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('upload.upload_page'))
    return render_template('login.html')


@main_bp.before_request
def block_sensitive_files():
    path = request.path.lower()
    blocked = [".db", ".sqlite", ".sqlite3", ".env", ".git", ".pyc"]
    for ext in blocked:
        if path.endswith(ext) or ("/" + ext.lstrip(".")) in path:
            return jsonify({"error": "Not Found"}), 404
