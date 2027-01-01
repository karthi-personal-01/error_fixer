import streamlit as st

from error_fixer.llm import explain_error


st.set_page_config(page_title="Error Answer", layout="centered")

page = st.sidebar.radio("Navigate", ["Home", "Error Solver"], key="page_nav")

if page == "Home":
    st.title("AI Error-Fixing Agent")
    st.write("A practical AI project for understanding software errors.")

    st.subheader("About the developer")
    st.write(
        "I am Karthick Raj, a B.Sc. Computer Science student specializing in "
        "DevOps and Cloud, currently studying AI and Machine Learning through "
        "Visalam/iHub IIT Patna. I’m interested in building practical AI/ML "
        "applications and growing into an ML Engineer or Data Scientist role."
    )
    st.caption("Relevant tools: Python | LangChain | Streamlit | OpenRouter")

    st.subheader("Why I built this")
    st.write(
        "This project turns a programming error into a clear explanation and "
        "a safe next step, making debugging easier to understand."
    )

    st.subheader("Project details")
    st.write(
        "This project accepts an error message or traceback and asks an AI model "
        "to explain the likely cause and suggest a next step. It uses Python, "
        "Streamlit, LangChain, and OpenRouter."
    )
    st.write(
        "Current scope: explain errors only. The app does not inspect project "
        "files, edit code, or run tests."
    )
    st.button(
        "Open Error Solver",
        on_click=lambda: st.session_state.update(page_nav="Error Solver"),
    )
else:
    st.title("Error Solver")
    st.write("Paste an error message or traceback to get a plain-language answer.")

    error_text = st.text_area(
        "Error message", height=220, placeholder="Paste your error here..."
    )

    if st.button("Get answer", type="primary"):
        if not error_text.strip():
            st.warning("Paste an error message first.")
        else:
            with st.spinner("Getting an answer..."):
                try:
                    answer = explain_error(error_text.strip())
                except RuntimeError as exc:
                    st.error(str(exc))
                else:
                    st.subheader("Answer")
                    st.write(answer)
