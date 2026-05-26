import streamlit as st
from summarizer import generate_summary

st.title("TextRank Summarizer")

text = st.text_area("Enter Text")
st.write("App Started")

num_sentences = st.slider(
    "Summary Length",
    1,
    15,
    3
)

if st.button("Generate Summary"):

    summary = generate_summary(
        text,
        num_sentences
    )

    st.subheader("Summary")
    st.write(summary)
    st.write(f"Summary Length: {len(summary)} characters")
    