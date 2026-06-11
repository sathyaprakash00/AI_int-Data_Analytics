import streamlit as st
import time
import random

st.set_page_config(
    page_title="Poetica Cosmos",
    page_icon="🌌",
    layout="wide"
)

# ===================== COSMIC SKY CSS =====================
st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at 20% 20%, rgba(168,85,247,0.35), transparent 35%),
        radial-gradient(circle at 80% 30%, rgba(34,211,238,0.30), transparent 40%),
        radial-gradient(circle at 50% 80%, rgba(236,72,153,0.25), transparent 40%),
        radial-gradient(circle at 30% 60%, rgba(255,255,255,0.05), transparent 50%),
        #020617;
    overflow: hidden;
}

/* ===================== MOON (SHARP + GLOW + DETAIL) ===================== */
.moon {
    position: fixed;
    top: 35px;
    right: 45px;
    width: 110px;
    height: 110px;
    border-radius: 50%;

    background:
        radial-gradient(circle at 30% 30%, #ffffff, #e5e7eb 40%, #9ca3af 70%, #6b7280);

    box-shadow:
        0 0 25px rgba(255,255,255,0.8),
        0 0 60px rgba(255,255,255,0.25),
        0 0 120px rgba(168,85,247,0.15);

    z-index: 1;
}

/* moon craters (more realistic) */
.moon::before,
.moon::after {
    content: "";
    position: absolute;
    background: rgba(0,0,0,0.18);
    border-radius: 50%;
}

.moon::before {
    width: 22px;
    height: 22px;
    top: 25px;
    left: 30px;
}

.moon::after {
    width: 14px;
    height: 14px;
    top: 60px;
    left: 65px;
}

/* ===================== TWINKLING STARS ===================== */
.star {
    position: fixed;
    width: 2px;
    height: 2px;
    background: white;
    border-radius: 50%;
    animation: twinkle 2.5s infinite ease-in-out;
    opacity: 0.7;
}

@keyframes twinkle {
    0%,100% {opacity: 0.2; transform: scale(1);}
    50% {opacity: 1; transform: scale(2);}
}

/* ===================== MOVING STARS (RIGHT → LEFT) ===================== */
.moving-star {
    position: fixed;
    width: 3px;
    height: 3px;
    background: white;
    border-radius: 50%;
    box-shadow: 0 0 10px white;

    animation: moveLeft linear infinite;
}

@keyframes moveLeft {
    from {
        transform: translateX(120vw);
        opacity: 0;
    }
    10% {opacity: 1;}
    to {
        transform: translateX(-20vw);
        opacity: 0;
    }
}

/* ===================== DIAGONAL FALLING STARS ===================== */
.falling-star {
    position: fixed;
    width: 2px;
    height: 80px;
    background: linear-gradient(to bottom, white, transparent);
    transform: rotate(45deg);
    opacity: 0;
    animation: fallDiagonal 6s infinite;
}

@keyframes fallDiagonal {
    0% {transform: translate(120vw, -20vh) rotate(45deg); opacity: 0;}
    20% {opacity: 1;}
    100% {transform: translate(-20vw, 120vh) rotate(45deg); opacity: 0;}
}

/* ===================== COSMIC DUST LAYER ===================== */
.dust {
    position: fixed;
    width: 2px;
    height: 2px;
    background: rgba(255,255,255,0.4);
    border-radius: 50%;
    animation: dustFloat 8s infinite ease-in-out;
}

@keyframes dustFloat {
    0%,100% {transform: translateY(0); opacity: 0.2;}
    50% {transform: translateY(-20px); opacity: 0.8;}
}

/* ===================== POEM BOX ===================== */
.poem-box {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(28px);
    padding: 30px;
    border-radius: 25px;
    color: white;
    font-size: 20px;
    line-height: 1.8;
    border: 1px solid rgba(255,255,255,0.15);
    position: relative;
    z-index: 2;
}

.title {
    text-align: center;
    font-size: 65px;
    color: white;
    text-shadow:
        0 0 20px #a855f7,
        0 0 40px #22d3ee;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# ===================== SKY ELEMENTS =====================
st.markdown("""
<div class="moon"></div>
""", unsafe_allow_html=True)

# ===================== STAR GENERATORS =====================
def render_stars():
    stars = ""
    for _ in range(80):
        x = random.randint(0, 100)
        y = random.randint(0, 100)
        delay = random.uniform(0, 3)

        stars += f"""
        <div class='star' style='left:{x}%; top:{y}%; animation-delay:{delay}s;'></div>
        """
    st.markdown(stars, unsafe_allow_html=True)

def render_moving_stars():
    stars = ""
    for _ in range(12):
        top = random.randint(0, 100)
        duration = random.uniform(6, 12)
        delay = random.uniform(0, 5)

        stars += f"""
        <div class='moving-star'
             style='top:{top}%; animation-duration:{duration}s; animation-delay:{delay}s;'>
        </div>
        """
    st.markdown(stars, unsafe_allow_html=True)

def render_falling_stars():
    stars = ""
    for _ in range(6):
        left = random.randint(0, 100)
        delay = random.uniform(0, 6)

        stars += f"""
        <div class='falling-star'
             style='left:{left}%; animation-delay:{delay}s;'>
        </div>
        """
    st.markdown(stars, unsafe_allow_html=True)

def render_dust():
    dusts = ""
    for _ in range(40):
        x = random.randint(0, 100)
        y = random.randint(0, 100)
        delay = random.uniform(0, 5)

        dusts += f"""
        <div class='dust'
             style='left:{x}%; top:{y}%; animation-delay:{delay}s;'>
        </div>
        """
    st.markdown(dusts, unsafe_allow_html=True)

# render sky layers
render_stars()
render_moving_stars()
render_falling_stars()
render_dust()

# ===================== TITLE =====================
st.markdown("<div class='title'>🌌 POETICA COSMOS</div>", unsafe_allow_html=True)

# ===================== INPUTS =====================
col1, col2 = st.columns(2)

with col1:
    topic = st.text_input("Topic", "Moonlight")

with col2:
    style = st.selectbox(
        "Style",
        ["Romantic", "Fantasy", "Nature", "Mystery", "Sad", "Inspirational"]
    )

# ===================== POEM ENGINE =====================
def generate_title(topic):
    return f"The Radiance of {topic} Beyond Time"

def generate_poem(topic, style):
    return f"""
A {style.lower()} wave flows through cosmic silence...

{topic} dissolves into glowing fragments of memory,
drifting across nebulae of forgotten thought.

Starlight bends around emotion itself,
as if the universe is remembering you.

Even infinity pauses to listen.
"""

# ===================== TYPE EFFECT =====================
def reveal_poem(poem):
    placeholder = st.empty()
    text = ""

    for line in poem.split("\n"):
        for char in line:
            text += char
            placeholder.markdown(
                f"<div class='poem-box'>{text}</div>",
                unsafe_allow_html=True
            )
            time.sleep(0.008)
        text += "<br><br>"

# ===================== GENERATE =====================
if st.button("✨ Generate Cosmic Poem"):

    with st.spinner("🌌 Brightening galaxies... aligning starlight..."):
        time.sleep(1.5)

        title = generate_title(topic)
        poem = generate_poem(topic, style)

    st.markdown(
        f"<h1 style='text-align:center;color:#facc15;text-shadow:0 0 20px #fff'>{title}</h1>",
        unsafe_allow_html=True
    )

    reveal_poem(poem)

    words = len(poem.split())

    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Words", words)
    with c2:
        st.metric("Style", style)
    with c3:
        st.metric("Cosmic Energy", f"{random.randint(80,99)}%")