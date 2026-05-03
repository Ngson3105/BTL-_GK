import streamlit as st

def show_promotions():
    st.header("🎁 Chiến dịch Khuyến mãi")
    st.date_input("Chọn thời gian chạy campaign")
    st.selectbox("Loại KM", ["Giảm giá %", "Mua 1 tặng 1", "Voucher cố định"])
    st.button("🚀 Kích hoạt chiến dịch")