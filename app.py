import streamlit as st
from llm import generate_response

st.set_page_config(
    page_title="Enterprise Assistant",
    page_icon="🤖",
)

st.title("🤖 Enterprise Assistant")
st.caption("An AI assistant built with Streamlit + Groq")

# Session state for chat history and exit flag
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "exited" not in st.session_state:
    st.session_state.exited = False

# If user has exited, show goodbye and stop
if st.session_state.exited:
    st.success("Assistant: Fading into the mainframe. Don't break any rules while I'm gone!")
else:
    with st.form("chat_form", clear_on_submit=True):
        user_query = st.text_input(
            "You:",
            placeholder="Ask me anything...",
        )
        submitted = st.form_submit_button("Ask")

    if submitted:
        query = user_query.strip()

        if not query:
            st.info("Assistant: Ah, a blank canvas. Let me guess... you are typing in invisible ink?")
        elif query.lower() in {"exit", "bye", "quit"}:
            st.session_state.exited = True
        else:
            try:
                with st.spinner("Thinking..."):
                    answer = generate_response(query)
                st.session_state.chat_history.append(("You", query))
                st.session_state.chat_history.append(("Assistant", answer))
            except Exception:
                st.error("Assistant: System error! My hamsters forgot to run on the wheel. Give them a second and try again.")

# Display chat history
for role, message in st.session_state.chat_history:
    if role == "You":
        st.markdown(f"**You:** {message}")
    else:
        st.markdown(f"**🤖 Assistant:** {message}")

#from llm import generate_response

# def main():
#     print ("Enterprise Assistant (type 'exit' to quit)\n")

#     while True:
#         question = input("You: ").strip()

#         if question.lower() in {"exit", "bye","quit"}:
#             print("Assistant: Fading into the mainframe. Don't break any rules while I'm gone!")
#             break

#         if not question:
#             print("Assistant: Ah, a blank canvas. Let me guess... you are typing in invisible ink?")
#             continue

#         try:
#             answer = generate_response(question)
#             print(f"Assistant: {answer}\n")
#         except Exception as e:
#                 print(f"System error! My hamsters forgot to run on the wheel. Give them a second and try again. {(e)}\n")

# if __name__ == "__main__":
#      main()

