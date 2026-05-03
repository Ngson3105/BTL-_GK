import streamlit as st

def show_analytics():
    st.header("📊 Báo cáo doanh thu")
    st.line_chart({"Doanh thu": [10, 20, 15, 30, 25]}) # Biểu đồ mẫu
    st.write("🔥 Top sản phẩm bán chạy: Áo thun, Quần Jean.")