from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models import db, User
from utils import rate_limit, validate_username, validate_email, validate_password

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['POST'])
@rate_limit(max_attempts=5, window_seconds=60)
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    user = User.query.filter_by(username=username).first()
    
    if user and user.check_password(password):
        session['user_id'] = user.id
        session['username'] = user.username
        flash('登录成功！', 'success')
        return redirect(url_for('upload.upload_page'))
    else:
        flash('用户名或密码错误！', 'error')
        return redirect(url_for('main.index'))


@auth_bp.route('/register', methods=['GET', 'POST'])
@rate_limit(max_attempts=3, window_seconds=120)
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        
        valid, msg = validate_username(username)
        if not valid:
            flash(msg, 'error')
            return redirect(url_for('auth.register'))
        
        valid, msg = validate_email(email)
        if not valid:
            flash(msg, 'error')
            return redirect(url_for('auth.register'))
        
        valid, msg = validate_password(password)
        if not valid:
            flash(msg, 'error')
            return redirect(url_for('auth.register'))
        
        if User.query.filter((User.username == username) | (User.email == email)).first():
            flash('用户名或邮箱已存在！', 'error')
            return redirect(url_for('auth.register'))
        
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        flash('注册成功！请登录', 'success')
        return redirect(url_for('main.index'))
    
    return render_template('register.html')


@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('已成功登出', 'success')
    return redirect(url_for('main.index'))
