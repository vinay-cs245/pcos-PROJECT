import streamlit as st


def apply_theme():
    st.markdown(
        """
        <style>
        :root {
            --ink: #20343b;
            --muted: #64777d;
            --teal: #167c74;
            --teal-dark: #0f625c;
            --lavender: #f0edf8;
            --line: #e4e9eb;
            --surface: #ffffff;
        }

        .stApp,
        [data-testid="stAppViewContainer"] {
            background: linear-gradient(160deg, #f8fafb 0%, #f5f4fa 100%);
            color: var(--ink);
        }

        [data-testid="stHeader"] {
            background: rgba(248, 250, 251, 0.88);
        }

        [data-testid="stSidebar"] {
            background: #ffffff;
            border-right: 1px solid var(--line);
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
            color: var(--muted);
        }

        .block-container {
            max-width: 1180px;
            padding-top: 2.2rem;
            padding-bottom: 3.5rem;
        }

        h1, h2, h3, h4 {
            color: var(--ink);
            letter-spacing: -0.035em;
        }

        h1 {
            font-weight: 750;
        }

        p, label, [data-testid="stCaptionContainer"] {
            color: var(--muted);
        }

        .pcos-hero {
            position: relative;
            overflow: hidden;
            padding: clamp(2rem, 5vw, 4rem);
            margin: 0 0 2rem;
            border: 1px solid rgba(255, 255, 255, 0.18);
            border-radius: 28px;
            color: #ffffff;
            background:
                radial-gradient(circle at 88% 18%, rgba(181, 222, 211, 0.32), transparent 25%),
                linear-gradient(125deg, #163d45 0%, #176f6b 58%, #438f83 100%);
            box-shadow: 0 18px 50px rgba(27, 71, 76, 0.14);
        }

        .pcos-hero .hero-kicker {
            margin: 0 0 0.8rem;
            color: #cce9df;
            font-size: 0.76rem;
            font-weight: 750;
            letter-spacing: 0.14em;
            text-transform: uppercase;
        }

        .pcos-hero h1 {
            max-width: 780px;
            margin: 0;
            color: #ffffff;
            font-size: clamp(2.2rem, 5vw, 3.7rem);
            line-height: 1.08;
        }

        .pcos-hero .hero-copy {
            max-width: 680px;
            margin: 1rem 0 0;
            color: #e0efed;
            font-size: 1.05rem;
            line-height: 1.7;
        }

        .section-eyebrow {
            margin: 1.5rem 0 0.25rem;
            color: var(--teal);
            font-size: 0.73rem;
            font-weight: 750;
            letter-spacing: 0.14em;
            text-transform: uppercase;
        }

        .feature-card {
            height: 100%;
            padding: 1.35rem;
            border: 1px solid var(--line);
            border-radius: 20px;
            background: var(--surface);
            box-shadow: 0 8px 26px rgba(32, 52, 59, 0.045);
        }

        .feature-icon {
            display: grid;
            width: 44px;
            height: 44px;
            margin-bottom: 1rem;
            place-items: center;
            border-radius: 14px;
            background: var(--lavender);
            font-size: 1.3rem;
        }

        .feature-card h3 {
            margin: 0 0 0.45rem;
            font-size: 1.1rem;
        }

        .feature-card p {
            margin: 0;
            line-height: 1.65;
        }

        .soft-note {
            padding: 1rem 1.2rem;
            border: 1px solid #dcebe7;
            border-radius: 16px;
            background: #edf6f3;
            color: #315d57;
            line-height: 1.6;
        }

        [data-testid="stMetric"] {
            padding: 1rem 1.1rem;
            border: 1px solid var(--line);
            border-radius: 18px;
            background: #ffffff;
            box-shadow: 0 6px 20px rgba(32, 52, 59, 0.04);
        }

        [data-testid="stAlert"] {
            border-radius: 16px;
        }

        [data-testid="stFileUploaderDropzone"] {
            border: 1px dashed #9bb9b4;
            border-radius: 18px;
            background: #fbfdfc;
        }

        .stButton > button[kind="primary"],
        .stButton > button[data-testid="stBaseButton-primary"] {
            min-height: 3rem;
            border: 0;
            border-radius: 14px;
            background: linear-gradient(110deg, var(--teal-dark), var(--teal));
            box-shadow: 0 8px 18px rgba(22, 124, 116, 0.16);
            color: #ffffff !important;
            font-weight: 700;
        }

        .stButton > button[kind="primary"] *,
        .stButton > button[data-testid="stBaseButton-primary"] * {
            color: #ffffff !important;
        }

        .stButton > button[kind="primary"]:hover,
        .stButton > button[data-testid="stBaseButton-primary"]:hover {
            border: 0;
            background: #0f625c;
            box-shadow: 0 10px 24px rgba(22, 124, 116, 0.22);
        }

        [data-testid="stChatInput"] {
            border: 1px solid #d5e1e2 !important;
            border-radius: 18px !important;
            background: #ffffff !important;
            box-shadow: 0 8px 24px rgba(32, 52, 59, 0.08);
        }

        [data-testid="stChatInput"] textarea,
        textarea[data-testid="stChatInputTextArea"] {
            color: var(--ink) !important;
            -webkit-text-fill-color: var(--ink) !important;
            caret-color: var(--teal);
            background: #ffffff !important;
        }

        [data-testid="stChatInput"] textarea::placeholder,
        textarea[data-testid="stChatInputTextArea"]::placeholder {
            color: #718388 !important;
            -webkit-text-fill-color: #718388 !important;
            opacity: 1;
        }

        [data-testid="stChatMessage"] {
            border: 1px solid var(--line);
            border-radius: 18px;
            background: #ffffff;
        }

        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li,
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] blockquote,
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] strong,
        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] em {
            color: var(--ink) !important;
        }

        [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li::marker {
            color: var(--teal-dark);
        }

        @media (max-width: 700px) {
            .block-container {
                padding-top: 1.2rem;
            }

            .pcos-hero {
                border-radius: 22px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
