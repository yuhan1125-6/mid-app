import streamlit as st
import time

st.set_page_config(
    page_title="에코퀴즈 - 환경 퀴즈 게임",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@300;400;600;700;900&family=Space+Mono:wght@400;700&display=swap');
 
html, body, [class*="css"] {
    font-family: 'Noto Sans KR', sans-serif;
    background-color: #f0faf2;
    color: #1b3a22;
}
 
/* 배경 */
.stApp {
    background: linear-gradient(160deg, #e8f8ec 0%, #f5fff7 40%, #e0f4ff 100%);
    min-height: 100vh;
}
 
/* 제목 카드 */
.header-card {
    background: linear-gradient(135deg, #ffffff 0%, #e8fced 100%);
    border: 2px solid #a5d6a7;
    border-radius: 24px;
    padding: 30px 32px;
    margin-bottom: 24px;
    text-align: center;
    box-shadow: 0 8px 32px rgba(76, 175, 80, 0.18), 0 2px 8px rgba(0,0,0,0.06);
}
 
.header-card h1 {
    font-size: 2.6rem;
    font-weight: 900;
    color: #2e7d32;
    margin: 0 0 6px 0;
    letter-spacing: -1px;
}
 
.header-card .subtitle {
    font-size: 0.85rem;
    color: #66bb6a;
    font-family: 'Space Mono', monospace;
    letter-spacing: 3px;
    text-transform: uppercase;
}
 
/* 제출자 배지 */
.submitter-badge {
    display: inline-flex;
    gap: 20px;
    background: linear-gradient(135deg, #e8f5e9, #f1f8e9);
    border: 1.5px solid #a5d6a7;
    border-radius: 40px;
    padding: 10px 28px;
    margin-top: 14px;
    font-size: 0.85rem;
    color: #388e3c;
}
.submitter-badge span { font-weight: 800; color: #2e7d32; }
 
/* 로그인 박스 */
.login-box {
    background: #ffffff;
    border: 1.5px solid #c8e6c9;
    border-radius: 24px;
    padding: 36px 32px;
    box-shadow: 0 4px 24px rgba(76,175,80,0.12);
}
 
/* 퀴즈 카드 */
.quiz-card {
    background: linear-gradient(135deg, #ffffff 0%, #f1fdf3 100%);
    border: 2px solid #a5d6a7;
    border-radius: 20px;
    padding: 28px 30px;
    margin-bottom: 20px;
    box-shadow: 0 4px 20px rgba(76,175,80,0.12);
}
 
.quiz-number {
    font-family: 'Space Mono', monospace;
    font-size: 0.78rem;
    color: #43a047;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 8px;
    font-weight: 700;
}
 
.quiz-question {
    font-size: 1.15rem;
    font-weight: 700;
    color: #1b3a22;
    line-height: 1.6;
    margin-bottom: 6px;
}
 
/* 결과 카드 */
.result-card {
    background: linear-gradient(135deg, #e8f5e9 0%, #f9fbe7 100%);
    border: 2px solid #81c784;
    border-radius: 24px;
    padding: 36px 32px;
    text-align: center;
    box-shadow: 0 8px 32px rgba(76,175,80,0.18);
    margin: 20px 0;
}
 
.score-big {
    font-size: 4.2rem;
    font-weight: 900;
    font-family: 'Space Mono', monospace;
    color: #2e7d32;
}
 
.result-msg {
    font-size: 1.3rem;
    font-weight: 700;
    margin-top: 8px;
    color: #388e3c;
}
 
/* 정답/오답 강조 */
.correct-box {
    background: #e8f5e9;
    border-left: 4px solid #43a047;
    border-radius: 8px;
    padding: 10px 16px;
    margin: 6px 0;
    color: #2e7d32;
    font-size: 0.9rem;
    font-weight: 600;
}
.wrong-box {
    background: #ffeaea;
    border-left: 4px solid #ef5350;
    border-radius: 8px;
    padding: 10px 16px;
    margin: 6px 0;
    color: #c62828;
    font-size: 0.9rem;
    font-weight: 600;
}
 
/* 진행바 */
.progress-track {
    background: #c8e6c9;
    border-radius: 99px;
    height: 10px;
    margin: 12px 0 20px;
    overflow: hidden;
}
.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #43a047, #8bc34a, #cddc39);
    border-radius: 99px;
    transition: width 0.5s ease;
}
 
/* 버튼 스타일 오버라이드 */
.stButton > button {
    background: linear-gradient(135deg, #43a047, #66bb6a) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 14px !important;
    font-weight: 700 !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    padding: 10px 24px !important;
    transition: all 0.2s !important;
    box-shadow: 0 4px 14px rgba(76,175,80,0.35) !important;
    font-size: 0.95rem !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #388e3c, #4caf50) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 7px 20px rgba(76,175,80,0.45) !important;
}
 
/* 입력 필드 */
.stTextInput > div > div > input {
    background: #f9fff9 !important;
    border: 1.5px solid #a5d6a7 !important;
    color: #1b3a22 !important;
    border-radius: 12px !important;
}
.stTextInput > div > div > input:focus {
    border-color: #43a047 !important;
    box-shadow: 0 0 0 3px rgba(76,175,80,0.15) !important;
}
 
/* 라디오 버튼 */
.stRadio > div { gap: 8px !important; }
.stRadio label { color: #2d5a34 !important; font-weight: 500 !important; }
 
/* 구분선 */
hr { border-color: #c8e6c9 !important; }
 
/* 알림 박스 */
.stSuccess, .stError, .stWarning, .stInfo {
    border-radius: 12px !important;
}
 
/* 진행도 텍스트 색 */
.progress-label { color: #388e3c !important; }
 
/* 숨기기 */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

STUDENT_ID = "2025404064"
STUDENT_NAME = "구진희"

@st.cache_data
def load_quiz_data():
    time.sleep(2) # 데이터 로딩 시뮬레이션
    return [
        {

            "id": 1,
            "category": "🌊 해양환경",
            "question": "전 세계 바다에 유입되는 플라스틱 쓰레기는 매년 약 얼마나 될까요?",
            "options": ["약 80만 톤", "약 800만 톤", "약 8,000만 톤", "약 8억 톤"],
            "answer": 1,
            "explanation": "매년 약 800만 톤의 플라스틱이 바다로 유입됩니다. 이는 1분마다 트럭 1대 분량이 바다에 버려지는 셈입니다."
        },
        {
            "id": 2,
            "category": "🌡️ 기후변화",
            "question": "산업화 이전 대비 지구 평균기온 상승을 1.5°C 이하로 제한하자는 목표를 담은 국제협약은?",
            "options": ["교토의정서", "몬트리올 의정서", "파리협정", "런던협약"],
            "answer": 2,
            "explanation": "2015년 채택된 파리협정은 지구 평균기온 상승을 1.5°C 이하로 억제하는 것을 목표로 합니다."
        },
        {
            "id": 3,
            "category": "♻️ 자원순환",
            "question": "페트(PET)병 하나가 자연에서 완전히 분해되는 데 걸리는 시간은?",
            "options": ["약 10년", "약 50년", "약 100년", "약 450년"],
            "answer": 3,
            "explanation": "PET 플라스틱은 자연에서 분해되는 데 약 450년이 걸립니다. 올바른 분리배출과 재활용이 중요한 이유입니다."
        },
        {
            "id": 4,
            "category": "🌳 생태계",
            "question": "현재 지구에서 생물종이 멸종되는 속도는 자연 배경 멸종률의 몇 배나 될까요?",
            "options": ["약 10배", "약 100배", "약 1,000배", "약 10,000배"],
            "answer": 2,
            "explanation": "현재 멸종 속도는 자연 배경 멸종률의 약 1,000배 이상으로, 과학자들은 이를 '6번째 대멸종'이라 부릅니다."
        },
        {
            "id": 5,
            "category": "⚡ 에너지",
            "question": "다음 중 탄소 배출이 가장 적은 발전 방식은?",
            "options": ["천연가스 발전", "원자력 발전", "태양광 발전", "풍력 발전"],
            "answer": 3,
            "explanation": "풍력 발전은 생애주기 탄소 배출량이 kWh당 약 7~15g CO₂로, 발전 방식 중 가장 낮은 수준에 속합니다."
        },
        {
            "id": 6,
            "category": "💧 수자원",
            "question": "지구 전체 물 중에서 인간이 직접 사용할 수 있는 담수의 비율은?",
            "options": ["약 70%", "약 30%", "약 3%", "약 0.3%"],
            "answer": 3,
            "explanation": "지구 물의 약 97%는 바닷물이며, 담수는 3%뿐입니다. 그 중 대부분이 빙하이므로 실제 사용 가능한 물은 0.3% 미만입니다."
        },
        {
            "id": 7,
            "category": "🌿 탄소중립",
            "question": "한국이 탄소중립(넷제로)을 달성하겠다고 선언한 목표 연도는?",
            "options": ["2030년", "2040년", "2050년", "2060년"],
            "answer": 2,
            "explanation": "대한민국은 2020년 '2050 탄소중립'을 선언하고, 이를 법제화한 '탄소중립기본법'을 2021년 제정했습니다."
        },
        {
            "id": 8,
            "category": "🏭 대기환경",
            "question": "미세먼지(PM2.5) 기준 '좋음' 단계의 농도 범위는?",
            "options": ["0~15 ㎍/㎥", "0~30 ㎍/㎥", "0~50 ㎍/㎥", "0~75 ㎍/㎥"],
            "answer": 0,
            "explanation": "환경부 기준으로 PM2.5 '좋음'은 0-15 ㎍/㎥, '보통'은 16-35 ㎍/㎥, '나쁨'은 36-75 ㎍/㎥입니다."
        },
        {
            "id": 9,
            "category": "🌾 식량환경",
            "question": "전 세계 온실가스 배출량 중 식량 시스템(농업·축산·유통 등)이 차지하는 비율은?",
            "options": ["약 5%", "약 10%", "약 25%", "약 50%"],
            "answer": 2,
            "explanation": "식량 시스템은 전 세계 온실가스의 약 25~30%를 차지합니다. 채식 위주의 식단 전환이 기후변화 완화에 효과적입니다."
        },
        {
            "id": 10,
            "category": "🌍 국제협약",
            "question": "오존층을 파괴하는 프레온가스(CFCs) 사용을 금지한 국제협약은?",
            "options": ["파리협정", "몬트리올 의정서", "교토의정서", "리우선언"],
            "answer": 1,
            "explanation": "1987년 채택된 몬트리올 의정서는 오존층 파괴 물질 규제에 성공한 역사상 가장 효과적인 환경협약으로 평가받습니다."
        },
    ]

@st.cache_data
def load_user_account():
    return {
        "admin":    {"password": "eco1234",  "display": "관리자"},
        "guest":    {"password": "guest",    "display": "게스트"},
    }

def init_session():
    defaults = {
        "logged_in": False,
        "username": None,
        "display_name": None,
        "quiz_started": False,
        "current_q": 0,
        "answers": {},
        "quiz_finished": False,
        "show_review": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_session()

st.markdown(f"""
<div class="header-card">
    <h1>🌿 EcoQuiz</h1>
    <div class="subtitle">환경 지식 테스트</div>
    <div class="submitter-badge">
        <div>학번 &nbsp;<span>{STUDENT_ID}</span></div>
        <div>|</div>
        <div>이름 &nbsp;<span>{STUDENT_NAME}</span></div>
    </div>
</div>
""", unsafe_allow_html=True)

if not st.session_state.logged_in:
    st.markdown("### 🔐 로그인")
    st.caption("계정 정보를 입력하여 퀴즈를 시작하세요.")

    col1, col2 = st.columns([1, 1])
    with col1:
        username = st.text_input("아이디", placeholder="아이디 입력")
    with col2:
        password = st.text_input("비밀번호", placeholder="비밀번호 입력", type="password")

    st.markdown("")
    if st.button("로그인", use_container_width=True):
        accounts = load_user_account()
        if not username or not password:
            st.error("아이디와 비밀번호를 모두 입력해주세요.")
        elif username in accounts and accounts[username]["password"] == password:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.session_state.display_name = accounts[username]["display"]
            st.success(f"{accounts[username]['display']}님, 환영합니다!")
            st.rerun()
        else:
            st.error("아이디 또는 비밀번호가 올바르지 않습니다.")

    st.markdown("---")
    st.caption("**테스트 계정** | ID: `guest` / PW: `guest`")

else:
    start = time.time()
    quiz_data = load_quiz_data()
    elapsed = time.time() - start

    if elapsed > 0.1:
        st.info(f"퀴즈 데이터 로딩 완료 ({elapsed:.2f}초)")
    else:
        st.success(f"캐시에서 즉시 로드! ({elapsed:.4f}초)")

    total_q = len(quiz_data)

    top_col1, top_col2 = st.columns([3, 1])
    with top_col1:
        st.markdown(f"**{st.session_state.display_name}**으로 로그인 중.")
    with top_col2:
        if st.button("로그아웃"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

    st.markdown("---")

    if not st.session_state.quiz_started and not st.session_state.quiz_finished:
        st.markdown("### 🌟 퀴즈 소개")
        st.markdown("""
        **EcoQuiz**는 환경에 대한 지식을 테스트하는 퀴즈 게임입니다. 
        총 10문제로 구성되어 있으며, 각 문제는 해양환경, 기후변화, 자원순환 등 다양한 환경 주제를 다룹니다.
        퀴즈를 통해 환경 문제에 대한 이해를 높이고, 지속 가능한 미래를 위한 행동을 고민해보세요!
        """)
        if st.button("퀴즈 시작하기", use_container_width=True):
            st.session_state.quiz_started = True
            st.rerun()
    
    elif st.session_state.quiz_started and not st.session_state.quiz_finished:
        idx = st.session_state.current_q
        q = quiz_data[idx]

        progress_pct = int((idx / total_q) * 100)
        st.markdown(f"""
        <div style="display:flex;justify-content:space-between;font-size:0.82rem;color:#81c784;margin-bottom:4px;">
            <span>진행도</span><span>{idx}/{total_q}</span>
        </div>
        <div class="progress-track">
            <div class="progress-fill" style="width:{progress_pct}%"></div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="quiz-card">
            <div class="quiz-number">문제 {idx + 1} / {total_q} &nbsp;·&nbsp; {q['category']}</div>
            <div class="quiz-question">{q['question']}</div>
        </div>
        """, unsafe_allow_html=True)

        choice = st.radio(
            "정답을 선택하세요.",
            options=q["options"],
            key=f"radio_{idx}",
            index=None,
        )

        col_prev, col_next = st.columns([1, 1])

        with col_prev:
            if idx > 0:
                if st.button("◀ 이전 문제"):
                    st.session_state.current_q -= 1
                    st.rerun()
        with col_next:
            btn_label = "다음 문제 ▶" if idx < total_q - 1 else "결과 보기"
            if st.button(btn_label, use_container_width=True):
                if choice is None:
                    st.warning("문제를 선택해주세요.")
                else:
                    chosen_idx = q["options"].index(choice)
                    st.session_state.answers[idx] = chosen_idx
                    if idx < total_q - 1:
                        st.session_state.current_q += 1
                    else:
                        st.session_state.quiz_started = False
                        st.session_state.quiz_finished = True
                    st.rerun()
        
        if idx in st.session_state.answers:
            saved = st.session_state.answers[idx]
            st.caption(f"선택한 답: {q['options'][saved]}")

    elif st.session_state.quiz_finished:
        answers = st.session_state.answers
        score = sum(
            1 for i, q in enumerate(quiz_data)
            if answers.get(i) == q["answer"]
        )
        pct = int((score / total_q) * 100)

        if pct == 100:
            grade, emoji = "환경 전문가", "🏆"
        elif pct >= 80:
            grade, emoji = "환경 수호자", "🌟"
        elif pct >= 60:
            grade, emoji = "에코 챌린저", "🌱"
        elif pct >= 40:
            grade, emoji = "환경 입문자", "🌿"
        else:
            grade, emoji = "지구를 지켜줘요!", "🌍"

        st.markdown(f"""
        <div class="result-card">
            <div style="font-size:2.5rem">{emoji}</div>
            <div class="score-big">{score} / {total_q}</div>
            <div class="result-msg">{grade}</div>
            <div style="color:#81c784;margin-top:8px;font-size:0.9rem">정답률 {pct}%</div>
        </div>
        """, unsafe_allow_html=True)

        col_r1, col_r2 = st.columns(2)
        with col_r1:
            if st.button("🔄 다시 도전", use_container_width=True):
                st.session_state.quiz_started  = True
                st.session_state.quiz_finished = False
                st.session_state.current_q     = 0
                st.session_state.answers       = {}
                st.rerun()
        with col_r2:
            if st.button("📋 문제별 해설 보기", use_container_width=True):
                st.session_state.show_review = not st.session_state.show_review
                st.rerun()
 
        # 해설 섹션
        if st.session_state.show_review:
            st.markdown("---")
            st.markdown("### 📚 문제별 해설")
            for i, q in enumerate(quiz_data):
                user_ans   = answers.get(i)
                is_correct = (user_ans == q["answer"])
 
                status  = "✅" if is_correct else "❌"
                box_cls = "correct-box" if is_correct else "wrong-box"
 
                with st.expander(f"{status} 문제 {i+1}. {q['category']}  —  {'정답' if is_correct else '오답'}"):
                    st.markdown(f"**Q.** {q['question']}")
                    if user_ans is not None:
                        st.markdown(
                            f"<div class='{box_cls}'>내 답: {q['options'][user_ans]}</div>",
                            unsafe_allow_html=True
                        )
                    st.markdown(
                        f"<div class='correct-box'>정답: {q['options'][q['answer']]}</div>",
                        unsafe_allow_html=True
                    )
                    st.info(f"💡 {q['explanation']}")