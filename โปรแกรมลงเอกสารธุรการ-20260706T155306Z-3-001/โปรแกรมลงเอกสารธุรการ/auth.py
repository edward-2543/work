import json
import os
import hashlib
import sys

def get_app_path():
    app_dir = os.path.join(os.environ["APPDATA"], "DocumentSystem")
    os.makedirs(app_dir, exist_ok=True)
    return app_dir

USER_FILE = os.path.join(get_app_path(), "users.json")




USER_FILE = os.path.join(get_app_path(), "users.json")
ADMIN_ANSWER = "paphakorn"


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def load_users():
    if not os.path.exists(USER_FILE):
        return {}
    try:
        with open(USER_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
            return {}
    except Exception:
        return {}



def save_users(users: dict):
    with open(USER_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=2)


def authenticate(username: str, password: str):
    users = load_users()

    if username not in users:
        return None

    stored_hash = users[username]["password"].strip()
    input_hash = hash_password(password).strip()

    print("HASH INPUT =", repr(input_hash))
    print("HASH FILE  =", repr(stored_hash))

    if stored_hash == input_hash:
        return users[username]["role"]

    return None

def has_admin():
    return any(info.get("role") == "admin" for info in load_users().values())

    


def can_register_admin(answer: str) -> bool:
    return answer and answer.strip().lower() == ADMIN_ANSWER


def register_user(username: str, password: str, role: str):
    if not username.strip() or not password:
        return False, "กรอกข้อมูลไม่ครบ"

    role = (role or "").strip().lower()
    if role not in ("user", "admin"):
        return False, "role ไม่ถูกต้อง"

    users = load_users()

    if username in users:
        return False, "มี username นี้แล้ว"

    if role == "admin":
        users = {u: info for u, info in users.items() if info.get("role") != "admin"}

    users[username] = {
        "password": hash_password(password),
        "role": role
    }

    save_users(users)
    return True, "สมัครสมาชิกสำเร็จ"
