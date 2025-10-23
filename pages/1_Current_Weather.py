import streamlit as st
import requests
import datetime

API_KEY = "4227172ba203c87a46acf699dca6544a"

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

st.set_page_config(page_title="Current Weather", page_icon="🌤️")
st.title("🌤️ สภาพอากาศปัจจุบัน")

# --- ฟังก์ชันสำหรับดึงข้อมูล (มี Cache) ---
@st.cache_data(ttl=600) # Cache ข้อมูลไว้ 10 นาที
def get_current_weather(city_name):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric",  # ใช้หน่วยเมตริก (เซลเซียส)
        "lang": "th"      
    }
    
    response = requests.get(BASE_URL, params=params)
    return response.json()

city = st.text_input("ป้อนชื่อเมือง (เช่น Phuket, Bangkok, London, Tokyo):", "Phuket")

if st.button("ค้นหา"):    
    with st.spinner(f"กำลังค้นหาสภาพอากาศสำหรับ {city}..."):
        data = get_current_weather(city)

    # ดึงไอคอนสภาพอากาศ
    weather_icon = data['weather'][0]['icon']
    icon_url = f"https://openweathermap.org/img/wn/{weather_icon}@2x.png"
    
    st.markdown(f"## {data['name']} ( {data['sys']['country']} )")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.image(icon_url, width=120)
        st.metric("สภาพอากาศ", data['weather'][0]['description'].capitalize())

    with col2:
        st.metric("อุณหภูมิปัจจุบัน", f"{data['main']['temp']:.2f} °C")
        st.metric("รู้สึกเหมือน", f"{data['main']['feels_like']:.2f} °C")

    st.write("---")
    
    col_wind, col_humidity, col_pressure = st.columns(3)
    with col_wind:
        st.metric("ความเร็วลม", f"{data['wind']['speed']} m/s")
    with col_humidity:
        st.metric("ความชื้น", f"{data['main']['humidity']} %")
    with col_pressure:
        st.metric("ความกดอากาศ", f"{data['main']['pressure']} hPa")

    # แสดงเวลาพระอาทิตย์ขึ้น/ตก
    sunrise = datetime.datetime.fromtimestamp(data['sys']['sunrise'], tz=datetime.timezone.utc)
    sunset = datetime.datetime.fromtimestamp(data['sys']['sunset'], tz=datetime.timezone.utc)
    
    # ปรับเป็นเวลาท้องถิ่น (ตาม timezone offset ที่ API ให้มา)
    local_tz = datetime.timezone(datetime.timedelta(seconds=data['timezone']))
    st.info(f"☀️ พระอาทิตย์ขึ้น: {sunrise.astimezone(local_tz).strftime('%H:%M:%S')} (เวลาท้องถิ่น)")
    st.info(f"🌙 พระอาทิตย์ตก: {sunset.astimezone(local_tz).strftime('%H:%M:%S')} (เวลาท้องถิ่น)")