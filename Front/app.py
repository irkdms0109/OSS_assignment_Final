import streamlit as st
import requests

API_URL = "http://backend:8000/recommend"

st.set_page_config(page_title="탁구 훈련 루틴 추천 앱", page_icon="🏓")

st.title("🏓 탁구 훈련 루틴 추천 앱")
st.write("현재 실력과 목표를 입력하면 맞춤형 탁구 훈련 루틴을 추천해드립니다.")

level = st.selectbox("현재 실력", ["초급", "중급", "상급"])
goal = st.selectbox("훈련 목표", ["서브 향상", "공격력 향상", "수비 안정", "실전 감각 향상"])
frequency = st.slider("주당 훈련 가능 횟수", 1, 7, 2)
weakness = st.selectbox("가장 보완하고 싶은 약점", ["리시브", "백핸드", "풋워크", "경기 운영"])
place = st.selectbox("주 훈련 장소", ["교외 체육관", "일반 탁구장", "동아리방(탁구장)", "기타"])

if st.button("추천 루틴 받기"):
    payload = {
        "level": level,
        "goal": goal,
        "frequency": frequency,
        "weakness": weakness,
        "place": place
    }

    try:
        response = requests.post(API_URL, json=payload, timeout=5)

        if response.status_code == 200:
            result = response.json()

            st.subheader(result["title"])

            st.markdown("### ✅ 추천 훈련 루틴")
            for item in result["routine"]:
                st.write(f"- {item}")

            st.markdown("### 📌 추천 이유")
            for reason in result["reasons"]:
                st.write(f"- {reason}")

            st.markdown("### 💡 훈련 팁")
            for tip in result["tips"]:
                st.write(f"- {tip}")

            st.info(result["place_note"])

        else:
            st.error("FastAPI 서버에서 오류가 발생했습니다.")

    except requests.exceptions.RequestException:
        st.error("FastAPI 서버와 연결할 수 없습니다. 서버 실행 상태를 확인해주세요.")