SECRET_KEY = "123456"  # 🚨 Hardcoded secret

def login(password):
    if password == "admin123":  # 🚨 Hardcoded password
        return True
    return False