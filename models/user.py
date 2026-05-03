from models.base import get_connection

class UserModel:
    @staticmethod
    def is_username_exists(username):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
        result = cursor.fetchone()
        conn.close()
        return result is not None