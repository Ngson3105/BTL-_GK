from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
    QLabel, QTableWidget, QTableWidgetItem, QHeaderView, QLineEdit
)
from controllers.product_controller import ProductController

class ProductPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        # Thanh tiêu đề & Tìm kiếm
        header_layout = QHBoxLayout()
        title = QLabel("📦 QUẢN LÝ SẢN PHẨM")
        title.setStyleSheet("font-size: 20px; font-weight: bold; color: #2c3e50;")
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Tìm theo tên hoặc Barcode...")
        self.search_input.setFixedWidth(300)
        self.search_input.setStyleSheet("padding: 8px; border-radius: 5px; border: 1px solid #ddd;")

        btn_add = QPushButton("+ Thêm sản phẩm")
        btn_add.setStyleSheet("background-color: #27ae60; color: white; padding: 8px 15px; font-weight: bold;")

        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.search_input)
        header_layout.addWidget(btn_add)
        layout.addLayout(header_layout)

        # Bảng dữ liệu
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["Barcode", "SKU", "Tên sản phẩm", "Danh mục", "Giá bán", "Kích cỡ/Màu"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setStyleSheet("QTableWidget { background-color: white; border-radius: 5px; }")
        
        layout.addWidget(self.table)
        self.load_data()

    def load_data(self):
        products = ProductController.get_all_products()
        self.table.setRowCount(len(products))
        for row, p in enumerate(products):
            self.table.setItem(row, 0, QTableWidgetItem(str(p['barcode'])))
            self.table.setItem(row, 1, QTableWidgetItem(str(p['sku'])))
            self.table.setItem(row, 2, QTableWidgetItem(p['name']))
            self.table.setItem(row, 3, QTableWidgetItem(p['category_name'] or "Chưa phân loại"))
            self.table.setItem(row, 4, QTableWidgetItem(f"{p['price']:,} VNĐ"))
            self.table.setItem(row, 5, QTableWidgetItem(f"{p['size']}/{p['color']}"))