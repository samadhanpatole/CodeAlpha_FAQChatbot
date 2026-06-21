import streamlit as st

st.title("🤖 Smart FAQ Chatbot")

question = st.text_input("Ask anything")

if st.button("Get Answer"):
    question = question.lower()

    if "java" in question:
        st.success("Java is a high-level object-oriented programming language used for web, mobile, and enterprise applications.")

    elif "python" in question:
        st.success("Python is an easy-to-learn programming language used in web development, AI, data science, and automation.")

    elif "oops" in question:ck
        st.success("OOPS stands for Object Oriented Programming System. It includes Encapsulation, Inheritance, Polymorphism, and Abstraction.")

    elif "react" in question:
        st.success("React is a JavaScript library used to build user interfaces.")

    elif ".net" in question:
        st.success(".NET is a Microsoft framework used for building web, desktop, and API applications.")

    elif "machine learning" in question:
        st.success("Machine Learning is a branch of AI where systems learn from data.")

    elif "sql" in question:
        st.success("SQL is a language used to manage and query databases.")

    elif "html" in question:
        st.success("HTML is the standard markup language used to create web pages.")

    elif "css" in question:
        st.success("CSS is used for styling web pages.")

    elif "javascript" in question:
        st.success("JavaScript is used to create dynamic and interactive web applications.")

    else:
        st.success("Sorry, I don't know that answer yet. Please ask about programming topics.")