import streamlit as st

st.set_page_config(
    page_title="Weather App Homepage",
    page_icon="🏠",
    layout="wide"
)

st.title("🌦️ ยินดีต้อนรับสู่ Weather App")
st.markdown("แอปพลิเคชันสำหรับตรวจสอบสภาพอากาศทั่วโลกแบบเรียลไทม์")
st.markdown("แอปนี้ดึงข้อมูลจาก OpenWeatherMap API")