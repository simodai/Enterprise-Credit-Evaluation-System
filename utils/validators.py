import re


def validate_username(username):
    if not username or not isinstance(username, str):
        return False, "用户名不能为空"
    username = username.strip()
    if len(username) < 2 or len(username) > 32:
        return False, "用户名长度应为2-32个字符"
    return True, None


def validate_email(email):
    if not email or not isinstance(email, str):
        return False, "邮箱不能为空"
    email = email.strip()
    if not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email):
        return False, "请输入有效的邮箱地址"
    return True, None


def validate_password(password):
    if not password or not isinstance(password, str):
        return False, "密码不能为空"
    if len(password) < 6:
        return False, "密码长度不能少于6个字符"
    return True, None
