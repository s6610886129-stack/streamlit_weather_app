import streamlit as st
import requests
import pandas as pd
import datetime

API_KEY = "4227172ba203c87a46acf699dca6544a"

BASE_URL = "https://api.openweathermap.org/data/2.5/forecast"

st.set_page_config(page_title="5 Day Forecast", page_icon="📊")
st.title("📊 พยากรณ์อากาศล่วงหน้า 5 วัน")
st.write("แสดงข้อมูลพยากรณ์ทุกๆ 3 ชั่วโมง")

# --- ฟังก์ชันสำหรับดึงข้อมูล (มี Cache) ---
@st.cache_data(ttl=600) # Cache ข้อมูลไว้ 10 นาที
def get_forecast_data(city_name):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric",
        "lang": "th"
    }
    
    response = requests.get(BASE_URL, params=params)
    return response.json()

# --- ฟังก์ชันสำหรับแปลงข้อมูล JSON เป็น DataFrame ---
def process_forecast_data(data):    
    forecast_list = []
    
    # ดึง timezone offset จาก API เพื่อปรับเวลาให้ถูกต้อง
    timezone_offset = data['city']['timezone']
    local_tz = datetime.timezone(datetime.timedelta(seconds=timezone_offset))

    for item in data['list']:
        dt_local = datetime.datetime.fromtimestamp(item['dt'], tz=datetime.timezone.utc).astimezone(local_tz)
        
        forecast_list.append({
            "เวลา (ท้องถิ่น)": dt_local,
            "อุณหภูมิ (°C)": item['main']['temp'],
            "รู้สึกเหมือน (°C)": item['main']['feels_like'],
            "สภาพอากาศ": item['weather'][0]['description'].capitalize(),
            "ความชื้น (%)": item['main']['humidity'],
            "ความเร็วลม (m/s)": item['wind']['speed'],
            "ไอคอน": f"https://openweathermap.org/img/wn/{item['weather'][0]['icon']}.png"
        })
    
    df = pd.DataFrame(forecast_list)
    return df

city = st.text_input("ป้อนชื่อเมือง (เช่น Phuket, Bangkok, London, Tokyo):", "Phuket")

if st.button("ค้นหาพยากรณ์"): 
    
    with st.spinner(f"กำลังค้นหาพยากรณ์สำหรับ {city}..."):
        data = get_forecast_data(city)

    df_forecast = process_forecast_data(data)
        
    st.write("---")
    st.header("กราฟแนวโน้มอุณหภูมิ")
    
    # สร้างกราฟเส้น
    chart_data = df_forecast.set_index("เวลา (ท้องถิ่น)")[["อุณหภูมิ (°C)", "รู้สึกเหมือน (°C)"]]
    st.line_chart(chart_data)
    
    st.write("---")
    st.header("ตารางข้อมูลพยากรณ์ (ทุก 3 ชั่วโมง)")
    
    # แสดงตาราง
    st.dataframe(
        df_forecast[[
            "เวลา (ท้องถิ่น)", 
            "อุณหภูมิ (°C)", 
            "สภาพอากาศ", 
            "ความชื้น (%)", 
            "ความเร็วลม (m/s)"
        ]],
        use_container_width=True,
        hide_index=True
    )