import sys
from views.layout_view import run_app
from models.base import create_tables

if __name__ == "__main__":
    # Bước 1: Khởi tạo database (Tạo bảng, thêm user mẫu)
    create_tables() 
    
    # Bước 2: Chạy giao diện App
    run_app()