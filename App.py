
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Wendel | A Life of Faith",
    page_icon="✦",
    layout="wide"
)

# COLORS AND DESIGN
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=Playfair+Display:wght@400;500;600;700&display=swap');

.stApp {
    background: #F3EFE5;
    color: #403A31;
}

.block-container {
    max-width: 1100px;
    padding-top: 3rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #403A31 !important;
}

p, span, div {
    font-family: 'DM Sans', sans-serif;
}

.hero {
    background: #E8E2D5;
    padding: 45px;
    border-radius: 22px;
    border: 1px solid #DCD2C1;
}

.eyebrow {
    color: #8B795B;
    letter-spacing: 4px;
    font-size: 11px;
    font-weight: 600;
}

.name {
    font-family: 'Playfair Display', serif;
    font-size: clamp(36px, 5vw, 58px);
    line-height: 1.15;
    color: #403A31;
    margin: 12px 0;
}

.subtitle {
    color: #77705F;
    font-size: 16px;
}

.section-label {
    color: #92805F;
    letter-spacing: 3px;
    font-size: 11px;
    font-weight: 600;
}

.info-card {
    background: #E9E4D9;
    border: 1px solid #DCD4C6;
    border-radius: 18px;
    padding: 25px;
    min-height: 170px;
}

.faith-card {
    background: #59614D;
    padding: 45px 30px;
    border-radius: 22px;
    text-align: center;
    color: #F5F0E5;
}

.faith-card h2 {
    color: #F5F0E5 !important;
}

.faith-card p {
    color: #E6DFD0;
}

.quote {
    font-family: 'Playfair Display', serif;
    font-size: 25px;
    font-style: italic;
    line-height: 1.6;
    color: #F5F0E5;
}

.footer {
    text-align: center;
    color: #928775;
    font-size: 12px;
    padding: 30px 0 10px;
}

div[data-testid="stImage"] img {
    border-radius: 20px;
    border: 5px solid #F9F6EF;
}

hr {
    border-color: #DDD4C5;
}
</style>
""", unsafe_allow_html=True)


# NAVIGATION
st.markdown("""
<div style="display:flex; justify-content:space-between;
align-items:center; padding-bottom:25px;">
    <span style="font-family:'Playfair Display';
    font-size:22px; font-weight:600; color:#59614D;">
    W.
    </span>
    <span style="font-size:11px; letter-spacing:2px;
    color:#928775;">
    PERSONAL PROFILE
    </span>
</div>
""", unsafe_allow_html=True)


# HERO SECTION

left, right = st.columns([1, 1.35], gap="large")

with left:
    photo = Path("wendel.jpg")

    if photo.exists():
        st.image(str(photo), use_container_width=True)
    else:
        st.warning("Please add your picture as wendel.jpg")

with right:
    st.markdown("""
    <div style="padding-top:35px;">
        <div class="eyebrow">A LIFE OF FAITH & PURPOSE</div>
        <div class="name">Wendel R.<br>Mabalatan</div>
        <div class="subtitle">
            A simple man with a heart full of faith.
        </div>
        <br>
        <p style="line-height:1.9; color:#6F685B;">
            Living life simply, finding joy in the things I love,
            and keeping my faith in God through every season
            of life.
        </p>
        <br>
        <div style="color:#8B795B; font-family:'Playfair Display';
        font-style:italic; font-size:17px;">
            "Let faith guide the way."
        </div>
    </div>
    """, unsafe_allow_html=True)



# ABOUT ME
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown('<div class="section-label">01 — ABOUT ME</div>',
            unsafe_allow_html=True)

st.markdown("<h2>Just a Simple Man.</h2>",
            unsafe_allow_html=True)

st.markdown("""
<p style="max-width:750px; line-height:2;
color:#70695D; font-size:16px;">
I believe that life does not have to be complicated.
I appreciate simple moments, enjoy doing the things
I love, and always carry my faith in God wherever
life takes me.
</p>
""", unsafe_allow_html=True)


# INTERESTS
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown('<div class="section-label">02 — MY INTERESTS</div>',
            unsafe_allow_html=True)

st.markdown("<h2>Things I Love.</h2>",
            unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("""
    <div class="info-card">
        <div style="font-size:32px;">🏆</div>
        <h3>Sports</h3>
        <p style="color:#77705F; line-height:1.8;">
        Staying active, enjoying competition,
        and appreciating the discipline and
        teamwork that sports bring.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <div style="font-size:32px;">🎵</div>
        <h3>Singing</h3>
        <p style="color:#77705F; line-height:1.8;">
        Expressing myself through music and
        finding happiness in every melody.
        </p>
    </div>
    """, unsafe_allow_html=True)


# FAITH
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown('<div class="section-label">03 — MY FAITH</div>',
            unsafe_allow_html=True)

st.markdown("""
<div class="faith-card">
    <div style="font-size:30px; margin-bottom:15px;">✝</div>
    <div style="font-size:11px; letter-spacing:4px;
    color:#D7C9A9;">MY FAVORITE BIBLE VERSE</div>
    <h2 style="font-size:35px; margin-top:15px;">
        Jeremiah 29:11
    </h2>
    <div class="quote">
        "For I know the plans I have for you..."
    </div>
    <p style="margin-top:20px; line-height:1.8;">
        A reminder to trust in God's plans,
        remain faithful, and have hope for
        what lies ahead.
    </p>
</div>
""", unsafe_allow_html=True)


# CLOSING
st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center; padding:35px 10px;">
    <div style="font-size:25px; color:#A88B61;">✦</div>
    <h2 style="font-size:32px;">
        Faith. Simplicity. Purpose.
    </h2>
    <p style="color:#8B8273; line-height:1.8;">
        One step at a time, trusting the path God has prepared.
    </p>
</div>

<div class="footer">
    MADE WITH PURPOSE · WENDEL R. MABALATAN
</div>
""", unsafe_allow_html=True)
