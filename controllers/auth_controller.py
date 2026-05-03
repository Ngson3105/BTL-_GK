from models.base import get_connection
from models.user import UserModel

class AuthController:
    @staticmethod
    def check_login(username, password):
        conn = get_connection()
        if conn:
            cursor = conn.cursor()
            # Kiểm tra trong bảng users của XAMPP
            cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
            user = cursor.fetchone()
            conn.close()
            return user is not None
        return False
    
    @staticmethod
    def register(username, password, fullname):
        if UserModel.is_username_exists(username):
            return False, "Tên đăng nhập đã tồn tại!"
        
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = "INSERT INTO users (username, password, full_name) VALUES (%s, %s, %s)"
            cursor.execute(query, (username, password, fullname))
            conn.commit()
            conn.close()
            return True, "Đăng ký thành công!"
        except Exception as e:
            return False, str(e)