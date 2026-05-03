from models.base import get_connection

class ProductController:
    @staticmethod
    def get_all_products():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT p.*, c.name as category_name 
            FROM products p 
            LEFT JOIN categories c ON p.category_id = c.id
        """
        cursor.execute(query)
        result = cursor.fetchall()
        conn.close()
        return result