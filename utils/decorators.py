import functools
import time
import threading
from flask import request, flash, redirect, url_for, session, jsonify

_login_attempts = {}
_login_lock = threading.Lock()


def rate_limit(max_attempts=5, window_seconds=60):
    def decorator(f):
        @functools.wraps(f)
        def wrapper(*args, **kwargs):
            ip = request.remote_addr
            now = time.time()
            with _login_lock:
                attempts = _login_attempts.get(ip, [])
                attempts = [t for t in attempts if now - t < window_seconds]
                if len(attempts) >= max_attempts:
                    flash("操作过于频繁，请稍后再试", "error")
                    return redirect(url_for("main.index"))
                attempts.append(now)
                _login_attempts[ip] = attempts
            return f(*args, **kwargs)
        return wrapper
    return decorator


def login_required(f):
    @functools.wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            if request.is_json or request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({'success': False, 'error': '请先登录'}), 401
            flash('请先登录', 'error')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function
