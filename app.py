import streamlit as st

from ui_theme import apply_theme


st.set_page_config(
    page_title="PCOS Care | Prediction System",
    page_icon="🩺",
    layout="wide"
)

apply_theme()

st.markdown(
    """
    <section class="pcos-hero">
        <p class="hero-kicker">PCOS Prediction System</p>
        <h1>A clearer way to explore PCOS risk.</h1>
        <p class="hero-copy">
            An educational decision-support experience using clinical,
            hormonal, and ultrasound information. Choose the assessment
            path that matches the information you have.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown('<p class="section-eyebrow">Assessment pathways</p>', unsafe_allow_html=True)
st.header("Start with the information available")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <article class="feature-card">
            <div class="feature-icon">🩺</div>
            <h3>Clinical &amp; hormonal</h3>
            <p>Explore a structured assessment using selected symptoms,
            cycle details, and hormone measurements.</p>
        </article>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <article class="feature-card">
            <div class="feature-icon">📋</div>
            <h3>Ultrasound measurements</h3>
            <p>Add follicle and endometrium measurements to the clinical
            and hormonal information.</p>
        </article>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
        <article class="feature-card">
            <div class="feature-icon">🔬</div>
            <h3>Ultrasound image</h3>
            <p>Receive a separate image-based assessment from an
            EfficientNetB0 model.</p>
        </article>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<p class="section-eyebrow">How it works</p>', unsafe_allow_html=True)
st.header("A guided, flexible workflow")

step1, step2, step3 = st.columns(3)

with step1:
    st.markdown(
        """
        <article class="feature-card">
            <div class="feature-icon">01</div>
            <h3>Share available details</h3>
            <p>Enter clinical and hormonal information, with ultrasound
            details or an image if available.</p>
        </article>
        """,
        unsafe_allow_html=True,
    )

with step2:
    st.markdown(
        """
        <article class="feature-card">
            <div class="feature-icon">02</div>
            <h3>Choose an assessment path</h3>
            <p>The prediction page selects the structured or image model
            based on the information provided.</p>
        </article>
        """,
        unsafe_allow_html=True,
    )

with step3:
    st.markdown(
        """
        <article class="feature-card">
            <div class="feature-icon">03</div>
            <h3>Review the result</h3>
            <p>See the model probability and its decision threshold,
            along with a clear educational-use reminder.</p>
        </article>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<p class="section-eyebrow">About this project</p>', unsafe_allow_html=True)
st.header("AI-assisted, not a diagnosis")
st.markdown(
    """
    <div class="soft-note">
        This project explores machine-learning patterns associated with PCOS.
        Predictions are for research and educational purposes only and do not
        replace evaluation or advice from a qualified healthcare professional.
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption("Use the navigation menu to open the PCOS prediction assessment or chatbot.")
