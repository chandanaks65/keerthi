import streamlit as st
import random
from questions import questions_db, yt_links

st.set_page_config(page_title="Skill Tester", layout="wide")

# ---------------------------------------------------------
# CSS – MOVE TIMER TO RIGHT SIDE
# ---------------------------------------------------------
st.markdown("""
<style>
.timer-box {
    position: fixed;
    top: 120px;
    right: 40px;
    background: #ffeaea;
    color: #b30000;
    padding: 14px 25px;
    border-radius: 12px;
    border: 3px solid #ff4d4d;
    font-size: 26px;
    font-weight: bold;
    z-index: 9999;
}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# HEADER WITH LOGO + NAME
# ---------------------------------------------------------
col1, col2 = st.columns([1, 6])

with col1:
    st.image("logo.png", width=80)   # Put your logo file in project folder

with col2:
    st.markdown("""
        <h1 style='margin-top: 15px; font-size: 40px; color:#2b2b2b;'>
            <span style='color:#ff4d4d;'>EduCoder</span> – Smart Programming Skill Tester
        </h1>
    """, unsafe_allow_html=True)


st.sidebar.header("Settings")

language = st.sidebar.selectbox(
    "Select Language",
    list(questions_db.keys())
)

# ---------------------------------------------------------
# SESSION INITIALIZATION
# ---------------------------------------------------------
if "questions" not in st.session_state:
    st.session_state.questions = []
    st.session_state.user_answers = {}
    st.session_state.submitted = False
    st.session_state.score = 0
    st.session_state.running = False
    st.session_state.time_left = 0

# ---------------------------------------------------------
# START TEST
# ---------------------------------------------------------
if st.button("Start Test"):
    all_qs = questions_db[language]
    num_qs = min(10, len(all_qs))

    st.session_state.questions = random.sample(all_qs, num_qs)
    st.session_state.user_answers = {}
    st.session_state.submitted = False
    st.session_state.score = 0

    st.session_state.time_left = 600  # 10 minutes
    st.session_state.running = True

    st.rerun()

# ---------------------------------------------------------
# TIMER + AUTO REFRESH USING JAVASCRIPT
# ---------------------------------------------------------
if st.session_state.running:
    st.markdown("""
        <script>
        setTimeout(function(){
            window.location.reload(1);
        }, 1000);
        </script>
    """, unsafe_allow_html=True)

    if st.session_state.time_left > 0:
        st.session_state.time_left -= 1
    else:
        st.session_state.submitted = True
        st.session_state.running = False
        st.rerun()

    mins = st.session_state.time_left // 60
    secs = st.session_state.time_left % 60
    st.markdown(f"<div class='timer-box'>{mins:02d}:{secs:02d}</div>", unsafe_allow_html=True)

# ---------------------------------------------------------
# DISPLAY QUESTIONS
# ---------------------------------------------------------
if st.session_state.questions and not st.session_state.submitted:
    st.write(f"### Answer these {len(st.session_state.questions)} {language.upper()} questions:")

    for i, (q, options, correct, explanation) in enumerate(st.session_state.questions):
        st.session_state.user_answers[i] = st.radio(
            q,
            options,
            key=f"q{i}",
            index=None
        )

    if st.button("Submit Test"):
        unanswered = [i for i, ans in st.session_state.user_answers.items() if ans is None]

        if len(unanswered) > 0:
            st.warning("⚠️ Please answer all questions before submitting.")
        else:
            st.session_state.submitted = True
            st.session_state.running = False
            st.rerun()

# ---------------------------------------------------------
# RESULTS SECTION
# ---------------------------------------------------------
if st.session_state.submitted:

    score = sum(
        1 for i, (_, _, correct, _) in enumerate(st.session_state.questions)
        if st.session_state.user_answers.get(i) == correct
    )

    st.success(f"Your Score: {score}/{len(st.session_state.questions)}")

    if score >= 8:
        st.balloons()

    if score <= 3:
        level = "beginner"
    elif score <= 7:
        level = "intermediate"
    else:
        level = "advanced"

    st.info(f"Your Level: **{level.upper()}**")

    if language in yt_links and level in yt_links[language]:
        st.write("### 📺 Recommended Video")
        st.video(yt_links[language][level])

    st.write("### 🔍 Explanations")

    for i, (q, options, correct, explanation) in enumerate(st.session_state.questions):
        st.write(f"**Q{i+1}: {q}**")
        st.write(f"- Correct Answer: **{correct}**")
        st.write(f"- Explanation: {explanation}")
        st.markdown("---")
