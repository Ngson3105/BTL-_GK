import mysql.connector

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",  # Mặc định XAMPP để trống
            database="store_db"  # Đảm bảo bạn đã tạo database này trong phpMyAdmin
        )
        return conn
    except mysql.connector.Error as err:
        print(f"Lỗi: {err}")
        return None

def create_tables():
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        # Tạo bảng users nếu chưa có
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                full_name VARCHAR(100)
            )
        """)
        # 1. Bảng danh mục sản phẩm
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL UNIQUE
            )
        """)
        # 2. Bảng sản phẩm (SKU, Barcode, Giá, Thuộc tính)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INT AUTO_INCREMENT PRIMARY KEY,
                barcode VARCHAR(50) UNIQUE,
                sku VARCHAR(50) UNIQUE,
                name VARCHAR(200) NOT NULL,
                category_id INT,
                price DECIMAL(15, 2),
                size VARCHAR(50),
                color VARCHAR(50),
                FOREIGN KEY (category_id) REFERENCES categories(id)
            )
        """)
        conn.commit()
        conn.close()
