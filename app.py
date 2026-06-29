import streamlit as st

from agent import run_agent


st.set_page_config(
    page_title="AI Store Support Agent"
)

st.title(
    "🛍️ AI Store Support Agent"
)

st.write(
    "Ask questions about your orders and products."
)


question = st.text_input(
    "Enter your question"
)


if st.button(
    "Ask"
):

    if question:

        answer = (
            run_agent(
                question
            )
        )

        st.success(
            answer
        )

    else:

        st.warning(
            "Please enter a question."
        )