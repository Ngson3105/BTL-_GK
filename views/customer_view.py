import streamlit as st

def show_customers():
    st.header("👥 Quản lý Khách hàng")
    st.text_input("Tìm khách hàng (SĐT/Tên)")
    st.dataframe({"Tên": ["Nguyễn Văn A"], "Hạng": ["Vàng"], "Điểm": [1500]})
    st.button("🎁 Tặng quà thành viên")