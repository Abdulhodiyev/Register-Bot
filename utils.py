from file_manager import read, append


def is_registered(user_id: int, course: str) -> bool:
    all_users = read(filename="users")

    for row in all_users:
        if len(row) > 2 and row[0] == str(user_id) and row[2] == course:
            return True
    return False

def save_user(data: dict):
    user_info = [
        str(data["user_id"]),
        data["language"],
        data["course"],
        data["full_name"],
        data["phone_number"],
        data["age"],
    ]
    append(filename="users", data=[user_info])