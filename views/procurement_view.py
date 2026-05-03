import streamlit as st

def show_procurement():
    st.header("🚚 Nhập hàng & Nhà cung cấp")
    st.button("➕ Tạo đơn mua hàng (PO)")
    st.write("Danh sách công nợ NCC:")
    st.error("NCC Alpha: 20.000.000 VNĐ (Quá hạn 3 ngày)")