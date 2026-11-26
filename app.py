import streamlit as st
import joblib
import re
import nltk
from nltk.corpus import stopwords

nltk.download('stopwords', quiet=True)
stop_words = set(stopwords.words('english'))

model = joblib.load('scam_model.pkl')
vectorizer = joblib.load('tfidf_vectorizer.pkl')

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return ' '.join(words)

st.set_page_config(page_title="AI Scam Checker", page_icon="🛡️")
st.title("🛡️ AI Scam Checker")
st.write("Check karein ke koi message **Scam** hai ya **Safe**.")

user_input = st.text_area("Yahan message paste karein:", height=150)

if st.button("Analyze Message", type="primary"):
    if not user_input.strip():
        st.warning("Pehle koi message toh likhein!")
    else:
        cleaned = clean_text(user_input)
        vector = vectorizer.transform([cleaned])
        prediction = model.predict(vector)[0]
        proba = model.predict_proba(vector)[0]
        confidence = max(proba) * 100

        st.markdown("### Result:")
        if prediction == 'spam':
            st.error(f"🚨 **Scam/Spam Detected!** (Confidence: {confidence:.2f}%)")
        else:
            st.success(f"✅ **Message looks Safe.** (Confidence: {confidence:.2f}%)")