import streamlit as st

st.set_page_config(page_title="Simple Chatbot", page_icon="🤖")

st.title("🤖 Simple AI Chatbot (Offline)")

st.write("Ask anything. This is a simple response bot.")

user_input = st.text_input("Enter your question:")

def generate_answer(question):
    question = question.lower()

    if "ai" in question:
        return "AI means Artificial Intelligence. It helps machines think and act like humans."
    elif "python" in question:
        return "Python is a programming language used for AI, web development, and data science."
    elif "machine learning" in question:
        return "Machine Learning is a part of AI where systems learn from data."
    elif "india" in question:
        return "India is a country in South Asia known for culture and technology."
    elif "elon musk" in question:
        return "Elon Musk is an entrepreneur known for Tesla and SpaceX."
    else:
        return "Sorry, I can only answer basic questions for now."

if st.button("Get Answer"):
    if user_input.strip():
        answer = generate_answer(user_input)
        st.success(answer)
    else:
        st.warning("Please enter a question")