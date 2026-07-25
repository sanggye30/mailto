import streamlit as st

st.set_page_config(
    page_title="상계고 시간표 조회",
    page_icon="📅",
    layout="centered"
)

st.title("📅 상계고 시간표 조회")

st.write("Google 계정으로 로그인하세요.")

if st.button("Google 로그인"):
    st.info("다음 단계에서 Google 로그인을 연결합니다.")
