import sys
from controllers.auth_controller import AuthController
from models.base import get_connection
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, 
    QHBoxLayout, QPushButton, QLabel, QFrame, QStackedWidget, QLineEdit, QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QFormLayout

class MainApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hệ Thống Quản Lý StoreManager")
        self.resize(1100, 700)
        
        self.page_stack = QStackedWidget()
        self.setCentralWidget(self.page_stack)
        
        self.init_login_page()      # Index 0
        self.init_main_dashboard()  # Index 1
        self.init_register_page()   # Index 2

        self.page_stack.setCurrentIndex(0)
        
        # Kiểm tra database ngay khi mở app
        self.check_db_status()

    # --- [GIAO DIỆN TRANG ĐĂNG KÝ] ---
    def init_register_page(self):
        self.reg_page = QWidget()
        self.reg_page.setStyleSheet("background-color: #34495e;")
        layout = QVBoxLayout(self.reg_page)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        reg_frame = QFrame()
        reg_frame.setFixedSize(500, 550) # Tăng chiều rộng để chứa Label cạnh ô nhập
        reg_frame.setStyleSheet("background-color: white; border-radius: 10px;")
        f_layout = QVBoxLayout(reg_frame)
        f_layout.setContentsMargins(40, 30, 40, 30)

        title = QLabel("ĐĂNG KÝ THÀNH VIÊN")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #2c3e50; margin-bottom: 20px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        f_layout.addWidget(title)

    # Sử dụng Form Layout để Label nằm cạnh ô nhập liệu
        form_container = QFormLayout()
        form_container.setSpacing(15)
        form_container.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)

    # Style chung cho Label và Input
        label_style = "font-size: 13px; font-weight: bold; color: #34495e;"
        input_style = "padding: 8px; border: 1px solid #ddd; border-radius: 4px;"

    # 1. Họ và tên
        lbl_fullname = QLabel("Họ và tên:")
        lbl_fullname.setStyleSheet(label_style)
        self.reg_fullname = QLineEdit()
        self.reg_fullname.setStyleSheet(input_style)
        form_container.addRow(lbl_fullname, self.reg_fullname)

    # 2. Tên đăng nhập
        lbl_user = QLabel("Tên đăng nhập:")
        lbl_user.setStyleSheet(label_style)
        self.reg_user = QLineEdit()
        self.reg_user.setStyleSheet(input_style)
        form_container.addRow(lbl_user, self.reg_user)

    # 3. Mật khẩu
        lbl_pass = QLabel("Mật khẩu:")
        lbl_pass.setStyleSheet(label_style)
        self.reg_pass = QLineEdit()
        self.reg_pass.setEchoMode(QLineEdit.EchoMode.Password)
        self.reg_pass.setStyleSheet(input_style)
        form_container.addRow(lbl_pass, self.reg_pass)

    # 4. Nhập lại mật khẩu
        lbl_repass = QLabel("Nhập lại mật khẩu:")
        lbl_repass.setStyleSheet(label_style)
        self.reg_repass = QLineEdit() # Biến mới để kiểm tra trùng khớp
        self.reg_repass.setEchoMode(QLineEdit.EchoMode.Password)
        self.reg_repass.setStyleSheet(input_style)
        form_container.addRow(lbl_repass, self.reg_repass)

        f_layout.addLayout(form_container)
        f_layout.addSpacing(30)

    # Nút bấm
        btn_reg = QPushButton("TẠO TÀI KHOẢN")
        btn_reg.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_reg.setStyleSheet("background-color: #27ae60; color: white; font-weight: bold; padding: 12px; border-radius: 5px;")
        btn_reg.clicked.connect(self.handle_register)

        btn_back = QPushButton("Quay lại Đăng nhập")
        btn_back.setStyleSheet("color: #3498db; border: none; text-decoration: underline;")
        btn_back.clicked.connect(lambda: self.page_stack.setCurrentIndex(0))

        f_layout.addWidget(btn_reg)
        f_layout.addWidget(btn_back, alignment=Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(reg_frame)
        self.page_stack.addWidget(self.reg_page)
        input_style = """
    QLineEdit {
        padding: 8px; 
        border: 1px solid #ddd; 
        border-radius: 4px;
        color: #2c3e50;    /* Màu chữ khi gõ */
        font-size: 14px;
    }
    QLineEdit:focus {
        border: 1px solid #3498db; /* Đổi màu viền khi đang gõ */
        background-color: #f7f9fb; /* Đổi màu nền nhẹ khi đang gõ */
    }
    """
        self.reg_fullname.setStyleSheet(input_style)
        self.reg_user.setStyleSheet(input_style)
        self.reg_pass.setStyleSheet(input_style)
        self.reg_repass.setStyleSheet(input_style)

    # --- [GIAO DIỆN TRANG ĐĂNG NHẬP] ---
    def init_login_page(self):
        self.login_page = QWidget()
        self.login_page.setStyleSheet("background-color: #2c3e50;")
        layout = QVBoxLayout(self.login_page)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

    # Khung đăng nhập
        login_frame = QFrame()
        login_frame.setFixedSize(450, 400) # Điều chỉnh kích thước để Label nằm ngang
        login_frame.setStyleSheet("background-color: white; border-radius: 10px;")
        frame_layout = QVBoxLayout(login_frame)
        frame_layout.setContentsMargins(40, 30, 40, 30)

        title = QLabel("ĐĂNG NHẬP HỆ THỐNG")
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #2c3e50; margin-bottom: 20px;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        frame_layout.addWidget(title)

    # Form Layout để Label nằm cạnh Input
        login_form = QFormLayout()
        login_form.setSpacing(15)
    
    # Định nghĩa màu chữ và style khi gõ (color: #2980b9 là màu xanh đậm)
        input_style = """
        QLineEdit {
            padding: 10px; 
            border: 1px solid #ddd; 
            border-radius: 5px;
            color: #2980b9;  /* Màu chữ khi gõ */
            font-size: 14px;
        }
        QLineEdit:focus {
            border: 2px solid #3498db;
            background-color: #f7f9fb;
        }
    """
        label_style = "font-size: 14px; font-weight: bold; color: #34495e;"

    # Ô nhập Tài khoản
        lbl_user = QLabel("Tài khoản:")
        lbl_user.setStyleSheet(label_style)
        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Nhập username...")
        self.user_input.setStyleSheet(input_style)
        login_form.addRow(lbl_user, self.user_input)

    # Ô nhập Mật khẩu
        lbl_pass = QLabel("Mật khẩu:")
        lbl_pass.setStyleSheet(label_style)
        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Nhập mật khẩu...")
        self.pass_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.pass_input.setStyleSheet(input_style)
        login_form.addRow(lbl_pass, self.pass_input)

        frame_layout.addLayout(login_form)
        frame_layout.addSpacing(20)

    # Nút Đăng nhập
        login_btn = QPushButton("ĐĂNG NHẬP")
        login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        login_btn.setStyleSheet("""
        QPushButton { 
            background-color: #3498db; 
            color: white; 
            font-weight: bold; 
            padding: 12px; 
            border-radius: 5px; 
        }
        QPushButton:hover { background-color: #2980b9; }
    """)
        login_btn.clicked.connect(self.handle_login)
        frame_layout.addWidget(login_btn)

    # Nút chuyển sang Đăng ký
        self.to_reg_btn = QPushButton("Chưa có tài khoản? Đăng ký ngay")
        self.to_reg_btn.setStyleSheet("color: #3498db; border: none; font-size: 12px; margin-top: 10px;")
        self.to_reg_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.to_reg_btn.clicked.connect(lambda: self.page_stack.setCurrentIndex(2))
        frame_layout.addWidget(self.to_reg_btn, alignment=Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(login_frame)
        self.page_stack.addWidget(self.login_page)

        

    # --- [GIAO DIỆN TRANG CHÍNH] ---
    def init_main_dashboard(self):
        self.main_page = QWidget()
        layout = QHBoxLayout(self.main_page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # --- SIDEBAR BÊN TRÁI ---
        sidebar = QFrame()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet("background-color: #2c3e50; border: none;")
        sidebar_layout = QVBoxLayout(sidebar)

        brand = QLabel("STORE MANAGER")
        brand.setStyleSheet("color: white; font-weight: bold; font-size: 18px; margin: 20px;")
        sidebar_layout.addWidget(brand)

        # TẠO CÁC NÚT MENU
        btn_trangchu = QPushButton("Trang chủ")
        btn_sanpham = QPushButton("Quản lý sản phẩm") # Đây là nút chúng ta sẽ kết nối
        btn_kho = QPushButton("Quản lý kho ")
        btn_banhang = QPushButton("Quản lý bán hàng")
        btn_khachhang = QPushButton("Quản lý khách hàng")
        btn_khuyenmai = QPushButton("Khuyến mãi")
        btn_donhang = QPushButton("Quản lý đơn hàng")
        btn_nhansu = QPushButton("Quản lý nhân sự")
        btn_thongke = QPushButton("Báo cáo thống kê")
        # Style cho các nút
        menu_style = "QPushButton { color: #ecf0f1; text-align: left; padding: 15px; border: none; font-weight: bold; } QPushButton:hover { background-color: #34495e; }"
        btn_trangchu.setStyleSheet(menu_style)
        btn_sanpham.setStyleSheet(menu_style)
        btn_kho.setStyleSheet(menu_style)
        btn_banhang.setStyleSheet(menu_style)
        btn_khachhang.setStyleSheet(menu_style)
        btn_khuyenmai.setStyleSheet(menu_style)
        btn_donhang.setStyleSheet(menu_style)
        btn_nhansu.setStyleSheet(menu_style)
        btn_thongke.setStyleSheet(menu_style)

        sidebar_layout.addWidget(btn_trangchu)
        sidebar_layout.addWidget(btn_sanpham)
        sidebar_layout.addWidget(btn_kho)
        sidebar_layout.addWidget(btn_banhang)
        sidebar_layout.addWidget(btn_khachhang)
        sidebar_layout.addWidget(btn_khuyenmai)
        sidebar_layout.addWidget(btn_donhang)
        sidebar_layout.addWidget(btn_nhansu)
        sidebar_layout.addWidget(btn_thongke)
        sidebar_layout.addStretch()

        # --- VÙNG NỘI DUNG BÊN PHẢI (SỬ DỤNG STACKED WIDGET) ---
        self.main_content_stack = QStackedWidget() 
        self.main_content_stack.setStyleSheet("background-color: white; border: none;")
        # Trang 1: Chào mừng (Trang chủ)
        self.page_welcome = QWidget()
        welcome_layout = QVBoxLayout(self.page_welcome)
        welcome_label = QLabel("Chào mừng bạn đến với phần mềm quản lý")
        welcome_label.setStyleSheet("font-size: 28px; font-weight: bold; color: #2c3e50;")
        welcome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome_layout.addWidget(welcome_label)

        # Trang 2: Quản lý sản phẩm (Import từ ProductPage)
        from views.product_view import ProductPage
        self.page_product_manage = ProductPage()

        # Thêm các trang vào Stack con
        self.main_content_stack.addWidget(self.page_welcome)        # Index 0
        self.main_content_stack.addWidget(self.page_product_manage) # Index 1

        # --- KẾT NỐI SỰ KIỆN CLICK ---
        btn_trangchu.clicked.connect(lambda: self.main_content_stack.setCurrentIndex(0))
        btn_sanpham.clicked.connect(lambda: self.main_content_stack.setCurrentIndex(1))

        # Thêm vào layout chính
        layout.addWidget(sidebar)
        layout.addWidget(self.main_content_stack) # Thay vì addWidget(content) cũ
        
        self.page_stack.addWidget(self.main_page)
        

    # --- [LOGIC XỬ LÝ] ---
    def handle_login(self):
        user = self.user_input.text()
        pw = self.pass_input.text()
        # Gọi AuthController.check_login (bạn cần đảm bảo hàm này có trong controller)
        if AuthController.check_login(user, pw):
            self.page_stack.setCurrentIndex(1)
        else:
            QMessageBox.warning(self, "Lỗi", "Sai tài khoản hoặc mật khẩu!")

    def handle_register(self):
        fullname = self.reg_fullname.text()
        user = self.reg_user.text()
        pw = self.reg_pass.text()

        if not user or not pw or not fullname:
            QMessageBox.warning(self, "Thông báo", "Vui lòng nhập đầy đủ thông tin!")
            return

        success, message = AuthController.register(user, pw, fullname)
        if success:
            QMessageBox.information(self, "Thành công", message)
            self.page_stack.setCurrentIndex(0)
        else:
            QMessageBox.critical(self, "Thất bại", message)

    def check_db_status(self):
        conn = get_connection()
        if conn:
            print("✅ Database Connected.")
            conn.close()
        else:
            QMessageBox.critical(self, "Lỗi Hệ Thống", "Không kết nối được MySQL XAMPP!")

def run_app():
    app = QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec())