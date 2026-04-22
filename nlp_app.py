import streamlit as st
import nltk
from nltk.stem.wordnet import WordNetLemmatizer
from textblob import TextBlob
import re

nltk.download("wordnet")
nltk.download("omw-1.4")

st.title("NLP Sentiment Analysis App")
st.subheader("Enter text for sentiment analysis")
user_input = st.text_area("Type your text here:")

if st.button("Analyze"):
    text = user_input

    text = re.sub(r"[^A-Za-z0-9]", " ", text)
    text = re.sub(r"\s", " ", text)
    text = re.sub(r"http\S+", " link ", text)
    text = re.sub(r"\b\d+(?:\.\d+)?\s+", "", text)

    text = text.split()

    lemmatizer = WordNetLemmatizer()
    lemmatized_words = [lemmatizer.lemmatize(word) for word in text]
    text = " ".join(lemmatized_words)

    blob = TextBlob(text)
    result = blob.sentiment.polarity

    if result > 0:
        custom_emoji = ":blush:"
        st.success("Happy : {}".format(custom_emoji))
    elif result < 0:
        custom_emoji = ":disappointed:"
        st.warning("Sad : {}".format(custom_emoji))
    else:
        custom_emoji = ":confused:"
        st.info("Confused : {}".format(custom_emoji))

    st.success("Polarity Score is: {}".format(result))