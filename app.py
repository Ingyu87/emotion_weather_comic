"""기존 수업 링크에서도 같은 편집기와 자료를 제공합니다."""
import streamlit as st
import streamlit.components.v1 as components

URL = "https://ingyu-classroom.vercel.app/apps/emotion_weather_comic/"
st.set_page_config(page_title="감정 4컷 만화", layout="wide", initial_sidebar_state="collapsed")
st.link_button("감정 4컷 만화 새 창에서 열기 ↗", URL)
components.iframe(URL, height=840, scrolling=True)
