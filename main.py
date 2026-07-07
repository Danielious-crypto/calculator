import streamlit as st
import math

st.set_page_config(
    page_title="Advanced Calculator",
    page_icon="🧮",
    layout="centered"
)

# -------------------
# CSS
# -------------------
st.markdown("""
<style>
.main {
    background-color: #111827;
}

.calc-display {
    font-size: 40px;
    text-align: right;
    padding: 20px;
    background-color: #1f2937;
    color: white;
    border-radius: 12px;
    margin-bottom: 10px;
}

/* Enforce larger buttons and clearer text. Use !important to override Streamlit defaults. */
.stButton > button, .stButton button {
    width: 100% !important;
    min-height: 80px !important;
    height: 80px !important;
    min-width: 64px !important;
    font-size: 28px !important;
    font-weight: 700 !important;
    border-radius: 12px !important;
    padding: 12px 16px !important;
    font-family: 'Segoe UI', Roboto, Arial, sans-serif !important;
    -webkit-font-smoothing: antialiased !important;
    -moz-osx-font-smoothing: grayscale !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    line-height: 1 !important;
}

/* Inner div that Streamlit places inside buttons can add its own padding; reset it */
.stButton > button > div, .stButton button > div {
    padding: 0 !important;
    margin: 0 !important;
}

/* Ensure text inside button is not transformed and remains bold/clear */
.stButton > button span, .stButton button span {
    font-size: 28px !important;
    font-weight: 700 !important;
    color: inherit !important;
}

/* Add a bit more spacing between columns so buttons can breathe */
.css-1lcbmhc { /* streamlit outer block spacing class (may vary) */
    gap: 12px !important;
}

/* Fallback selectors for generated classes: make sure rounded pills are larger */
button[kind], button[data-baseweb], .stButton > button {
    min-height: 80px !important;
}

</style>
""", unsafe_allow_html=True)

# -------------------
# Session State
# -------------------
if "expression" not in st.session_state:
    st.session_state.expression = ""

if "history" not in st.session_state:
    st.session_state.history = []

# -------------------
# Display
# -------------------
st.title("🧮 Smart Calculator")

st.markdown(
    f"""
    <div class="calc-display">
    {st.session_state.expression or "0"}
    </div>
    """,
    unsafe_allow_html=True
)

# -------------------
# Functions
# -------------------
def add_to_expression(value):
    st.session_state.expression += value

def clear():
    st.session_state.expression = ""

def delete_last():
    st.session_state.expression = st.session_state.expression[:-1]

def calculate():
    try:
        expr = st.session_state.expression

        expr = expr.replace("^", "**")

        result = eval(
            expr,
            {
                "__builtins__": None,
                "log": math.log,
                "sqrt": math.sqrt,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "pi": math.pi,
                "e": math.e
            }
        )

        st.session_state.history.append(
            f"{st.session_state.expression} = {result}"
        )

        st.session_state.expression = str(result)

    except:
        st.session_state.expression = "Error"

# -------------------
# Row 1
# -------------------
c1, c2, c3, c4 = st.columns(4)

with c1:
    if st.button("AC"):
        clear()

with c2:
    if st.button("DEL"):
        delete_last()

with c3:
    if st.button("%"):
        add_to_expression("%")

with c4:
    if st.button("/"):
        add_to_expression("/")

# -------------------
# Row 2
# -------------------
c1, c2, c3, c4 = st.columns(4)

with c1:
    if st.button("7"):
        add_to_expression("7")

with c2:
    if st.button("8"):
        add_to_expression("8")

with c3:
    if st.button("9"):
        add_to_expression("9")

with c4:
    if st.button("*"):
        add_to_expression("*")

# -------------------
# Row 3
# -------------------
c1, c2, c3, c4 = st.columns(4)

with c1:
    if st.button("4"):
        add_to_expression("4")

with c2:
    if st.button("5"):
        add_to_expression("5")

with c3:
    if st.button("6"):
        add_to_expression("6")

with c4:
    if st.button("-"):
        add_to_expression("-")

# -------------------
# Row 4
# -------------------
c1, c2, c3, c4 = st.columns(4)

with c1:
    if st.button("1"):
        add_to_expression("1")

with c2:
    if st.button("2"):
        add_to_expression("2")

with c3:
    if st.button("3"):
        add_to_expression("3")

with c4:
    if st.button("+"):
        add_to_expression("+")

# -------------------
# Row 5
# -------------------
c1, c2, c3, c4 = st.columns(4)

with c1:
    if st.button("0"):
        add_to_expression("0")

with c2:
    if st.button("."):
        add_to_expression(".")

with c3:
    if st.button("^"):
        add_to_expression("^")

with c4:
    if st.button("="):
        calculate()

# -------------------
# Scientific Functions
# -------------------
st.markdown("### 과학 계산 기능")

c1, c2, c3, c4 = st.columns(4)

with c1:
    if st.button("log("):
        add_to_expression("log(")

with c2:
    if st.button("sqrt("):
        add_to_expression("sqrt(")

with c3:
    if st.button("sin("):
        add_to_expression("sin(")

with c4:
    if st.button("cos("):
        add_to_expression("cos(")

c1, c2 = st.columns(2)

with c1:
    if st.button("tan("):
        add_to_expression("tan(")

with c2:
    if st.button(")"):
        add_to_expression(")")

# -------------------
# History
# -------------------
st.markdown("---")
st.subheader("📜 계산 기록")

if st.session_state.history:
    for item in reversed(st.session_state.history):
        st.write(item)
else:
    st.write("아직 계산 기록이 없습니다.")
