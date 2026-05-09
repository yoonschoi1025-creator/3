import streamlit as st
import random
import time

# 1. 페이지 설정 및 화사한 디자인 (CSS)
st.set_page_config(page_title="오늘의 코디", layout="centered")

st.markdown("""
    <style>
    /* 화사한 파스텔 그라데이션 배경 */
    .stApp {
        background: linear-gradient(120deg, #fdfbfb 0%, #ebedee 100%);
        background-attachment: fixed;
    }
    
    /* 화사한 애니메이션 효과 */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* 모던한 카드 디자인 */
    .ootd-card {
        background: white;
        border-radius: 25px;
        padding: 40px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.05);
        text-align: center;
        animation: fadeIn 0.8s ease-out;
        border: 1px solid #f0f0f0;
    }

    .label { color: #aaa; font-size: 0.9rem; font-weight: 600; letter-spacing: 1px; margin-top: 20px; }
    .value { color: #333; font-size: 1.8rem; font-weight: 700; margin-bottom: 10px; }
    .icon { font-size: 3rem; margin-bottom: 10px; }
    
    /* 버튼 스타일 커스텀 */
    .stButton>button {
        width: 100%;
        border-radius: 50px;
        border: none;
        background: linear-gradient(to right, #ffecd2 0%, #fcb69f 100%);
        color: #444;
        font-weight: bold;
        padding: 15px;
        transition: 0.3s;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. 한국어 데이터셋 (아이템 + 이모지)
items = {
    "상의": [
        {"name": "오버핏 화이트 셔츠", "img": "👕"},
        {"name": "차콜 캐시미어 니트", "img": "🧶"},
        {"name": "미니멀 블랙 블레이저", "img": "🧥"},
        {"name": "베이지 스트라이프 티셔츠", "img": "👕"}
    ],
    "하의": [
        {"name": "와이드 중청 데님", "img": "👖"},
        {"name": "스트레이트 슬랙스", "img": "👖"},
        {"name": "크림색 치노 팬츠", "img": "👖"},
        {"name": "울 트라우저", "img": "🩳"}
    ],
    "액세서리": [
        {"name": "실버 스퀘어 워치", "img": "⌚"},
        {"name": "가죽 벨트", "img": "🏷️"},
        {"name": "심플한 체인 목걸이", "img": "⛓️"},
        {"name": "뿔테 안경", "img": "👓"}
    ]
}

st.write("# 🕊️ 오늘의 무드 찾기")
st.write("당신을 위한 모던한 코디를 제안합니다.")

if st.button("오늘 뭐 입지?"):
    with st.spinner('스타일을 분석 중입니다...'):
        time.sleep(0.8)
        
        top = random.choice(items["상의"])
        bottom = random.choice(items["하의"])
        acc = random.choice(items["액세서리"])

        st.markdown(f"""
            <div class="ootd-card">
                <div class="label">TOP</div>
                <div class="icon">{top['img']}</div>
                <div class="value">{top['name']}</div>
                
                <hr style="border:0.5px solid #f5f5f5; margin: 20px 0;">
                
                <div class="label">BOTTOM</div>
                <div class="icon">{bottom['img']}</div>
                <div class="value">{bottom['name']}</div>
                
                <hr style="border:0.5px solid #f5f5f5; margin: 20px 0;">
                
                <div class="label">ACCESSORY</div>
                <div class="icon">{acc['img']}</div>
                <div class="value">{acc['name']}</div>
            </div>
        """, unsafe_allow_html=True)
else:
    st.write("---")
    st.info("버튼을 클릭해 오늘의 추천을 확인하세요!")
