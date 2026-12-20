
import streamlit as st
import streamlit.components.v1 as components
import base64
import re
from pathlib import Path

st.set_page_config(
    page_title="Baseline Test",
    page_icon="🌃",
    layout="centered"
)

# Загружаем фоновое изображение
image_path = Path(__file__).parent / "cyberpunk_background.png"

with open(image_path, "rb") as image_file:
    background = base64.b64encode(image_file.read()).decode()


# Вопросы и правильные ответы
questions = [
    {
        "question": "Have you ever felt that your world was closing in around you?",
        "answer": "Cells"
    },
    {
        "question": "Do you understand what it means to be confined?",
        "answer": "Cells"
    },
    {
        "question": "What connects one cell to another?",
        "answer": "Interlinked"
    },
    {
        "question": "Can separate parts exist as one?",
        "answer": "Interlinked"
    },
    {
        "question": "Where are all the cells connected?",
        "answer": "Within cells interlinked"
    },
    {
        "question": "Are you part of something greater than yourself?",
        "answer": "Within cells interlinked"
    },
    {
        "question": "Can you feel the connection inside you?",
        "answer": "Within cells interlinked"
    },
    {
        "question": "Repeat the phrase. Where are the cells connected?",
        "answer": "Within cells interlinked"
    }
]


# Состояние приложения
if "started" not in st.session_state:
    st.session_state.started = False

if "question_index" not in st.session_state:
    st.session_state.question_index = 0

if "error" not in st.session_state:
    st.session_state.error = False


# Оформление сайта
st.markdown(f"""
<style>

.stApp {{
    background:
        linear-gradient(
            rgba(0, 5, 15, 0.68),
            rgba(0, 5, 15, 0.78)
        ),
        url("data:image/png;base64,{background}");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    background-repeat: no-repeat;

    color: #dffaff;
}}

.main .block-container {{
    max-width: 850px;
    padding-top: 10vh;
}}

h1, h2, p, label {{
    font-family: Consolas, monospace !important;
}}

.neon-title {{
    color: #e5fbff;
    text-align: center;
    font-size: 52px;
    font-weight: bold;
    text-shadow:
        0 0 10px #00eaff,
        0 0 25px #00bfff,
        0 0 50px #008cff;
    letter-spacing: 5px;
}}

.question {{
    color: #e5fbff;
    text-align: center;
    font-size: 27px;
    line-height: 1.6;
    text-shadow: 0 0 15px #00cfff;
    margin-top: 70px;
    margin-bottom: 20px;
}}

.answer-hint {{
    color: #ff4de1;
    text-align: center;
    font-size: 21px;
    text-shadow:
        0 0 10px #ff00cc,
        0 0 20px #ff00cc;
    margin-bottom: 45px;
}}

.subtitle {{
    color: #70dfff;
    text-align: center;
    letter-spacing: 5px;
    font-size: 16px;
}}

.stTextInput input {{
    background-color: rgba(7, 21, 34, 0.9);
    color: #ffffff;
    border: 1px solid #00cfff;
    border-radius: 4px;
    text-align: center;
    font-size: 20px;
}}

.stButton button,
.stFormSubmitButton button {{
    background: rgba(0, 10, 25, 0.65);
    color: #00eaff;
    border: 1px solid #00eaff;
    border-radius: 3px;
    width: 100%;
    font-family: Consolas, monospace;
    letter-spacing: 3px;
    transition: 0.3s;
}}

.stButton button:hover,
.stFormSubmitButton button:hover {{
    background: #00cfff;
    color: #02050b;
    box-shadow: 0 0 25px #00cfff;
    border-color: #00cfff;
}}

.success-message {{
    color: #ff4de1;
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    text-shadow:
        0 0 10px #ff00cc,
        0 0 25px #ff00cc,
        0 0 50px #00eaff;
    letter-spacing: 3px;
}}

</style>
""", unsafe_allow_html=True)


# ПРИВЕТСТВЕННЫЙ ЭКРАН
if not st.session_state.started:

    st.markdown(
        '<div class="neon-title">HELLO, STAS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'BASELINE TEST // VOIGHT-KAMPFF SYSTEM'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown("<br><br>", unsafe_allow_html=True)

    if st.button("BEGIN TEST"):
        st.session_state.started = True
        st.rerun()


# ЭКРАН ВОПРОСОВ
elif st.session_state.question_index < len(questions):

    index = st.session_state.question_index
    current_question = questions[index]

    st.markdown(
        f'<div class="subtitle">'
        f'BASELINE TEST // QUESTION {index + 1} / {len(questions)}'
        f'</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="question">'
        f'{current_question["question"]}'
        f'</div>',
        unsafe_allow_html=True
    )

    # Правильный ответ в скобках
    st.markdown(
        f'<div class="answer-hint">'
        f'({current_question["answer"]})'
        f'</div>',
        unsafe_allow_html=True
    )

    with st.form("answer_form", clear_on_submit=True):

        user_answer = st.text_input(
            "YOUR RESPONSE",
            placeholder="Enter your answer..."
        )

        submitted = st.form_submit_button("CONFIRM RESPONSE")

    if submitted:

        def normalize(text):
            return re.sub(r"[^a-z]", "", text.lower())

        correct_answer = current_question["answer"]

        if normalize(user_answer) == normalize(correct_answer):

            st.session_state.error = False
            st.session_state.question_index += 1
            st.rerun()

        else:
            st.session_state.error = True

    if st.session_state.error:

        st.markdown(
            '<p style="color:#ff3864;text-align:center;'
            'text-shadow:0 0 10px #ff1744;">'
            'INCORRECT RESPONSE. TRY AGAIN.'
            '</p>',
            unsafe_allow_html=True
        )


# ФИНАЛЬНЫЙ ЭКРАН
else:

    st.balloons()

    st.markdown(
        '<div class="neon-title">TEST COMPLETE</div>',
        unsafe_allow_html=True
    )

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.markdown(
        '<div class="success-message">'
        'ПОЗДРАВЛЯЮ,<br>ВЫ АНДРОИД'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'IDENTITY CONFIRMED // REPLICANT DETECTED'
        '</div>',
        unsafe_allow_html=True
    )

    components.html("""
    <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.3/dist/confetti.browser.min.js"></script>

    <script>
        const duration = 5000;
        const end = Date.now() + duration;

        const colors = [
            '#00eaff',
            '#ff00cc',
            '#ffffff',
            '#7b2cff'
        ];

        (function frame() {

            confetti({
                particleCount: 7,
                angle: 60,
                spread: 65,
                origin: { x: 0 },
                colors: colors
            });

            confetti({
                particleCount: 7,
                angle: 120,
                spread: 65,
                origin: { x: 1 },
                colors: colors
            });

            if (Date.now() < end) {
                requestAnimationFrame(frame);
            }

        })();
    </script>
    """, height=0)

    st.markdown("<br><br>", unsafe_allow_html=True)

    if st.button("RESTART TEST"):

        st.session_state.started = False
        st.session_state.question_index = 0
        st.session_state.error = False

        st.rerun()
