import streamlit as st

def show_login():
    st.subheader("🔐 Đăng nhập hệ thống")
    with st.form("login_form"):
        username = st.text_input("Tên đăng nhập")
        password = st.text_input("Mật khẩu", type="password")
        submit = st.form_submit_with_button("Đăng nhập")
        
        if submit:
            # Gọi tới auth_controller.py để kiểm tra
            st.success(f"Chào mừng {username}!")

def show_register():
    st.subheader("📝 Đăng ký nhân viên mới")
    with st.form("reg_form"):
        new_user = st.text_input("Tên tài khoản")
        new_pass = st.text_input("Mật khẩu", type="password")
        role = st.selectbox("Quyền hạn", ["Staff", "Manager", "Admin"])
        if st.form_submit_with_button("Tạo tài khoản"):
            st.info("Yêu cầu đã được gửi tới Controller.")