import streamlit as st
from chatbot_backend import ask_chatbot
from ui_theme import apply_theme


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="PCOS Wellness Chat",
    page_icon="💬",
    layout="wide"
)

apply_theme()

st.markdown(
    """
    <section class="pcos-hero">
        <p class="hero-kicker">PCOS wellness companion</p>
        <h1>Questions are a good place to start.</h1>
        <p class="hero-copy">
            Ask about PCOS, lifestyle, movement, nutrition, and sleep.
            Responses are general educational information.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="soft-note">
        This chat is not a substitute for professional medical advice.
        For personal symptoms or treatment decisions, consult a qualified
        healthcare professional.
    </div>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# Chat history
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# Display previous messages
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# --------------------------------------------------
# User input
# --------------------------------------------------

user_question = st.chat_input(
    "Ask a question about PCOS, nutrition, movement, or sleep..."
)


# --------------------------------------------------
# Process question
# --------------------------------------------------

if user_question:

    # Display user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    with st.chat_message("user"):
        st.markdown(user_question)


    # Generate chatbot response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                response = ask_chatbot(
                    user_question
                )

                st.markdown(response)

                # Save response
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response
                    }
                )

            except Exception as e:

                st.error(
                    "Sorry, I couldn't generate a response. "
                    "Make sure Ollama is running."
                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": "Sorry, I couldn't generate a response."
                    }
                )