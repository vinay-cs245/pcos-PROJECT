import streamlit as st
from chatbot_backend import ask_chatbot


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="PCOS Chatbot",
    page_icon="💬",
    layout="centered"
)


# --------------------------------------------------
# Title
# --------------------------------------------------

st.title("💬 PCOS Health & Lifestyle Chatbot")

st.write(
    "Ask questions about PCOS, diet, exercise, sleep, "
    "and healthy lifestyle practices."
)

st.info(
    "This chatbot provides general educational information "
    "and is not a substitute for professional medical advice."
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
    "Ask a question about PCOS..."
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