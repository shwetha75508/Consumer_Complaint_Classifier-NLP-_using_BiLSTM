import streamlit as st
import pandas as pd
import numpy as np
import joblib
import tensorflow as tf
from keras.preprocessing.sequence import pad_sequences


# Page Configuration
st.set_page_config(
    page_title="Consumer Complaint Classifier",
    page_icon="📋",
    layout="centered"
)

# Initialize Session State
if "complaint_text" not in st.session_state:
    st.session_state.complaint_text = ""

# CSS
st.markdown("""
<style>

/* App Title Banner */
.title-banner {
    background: linear-gradient(90deg, #1E3A8A, #2563EB);
    padding: 24px;
    border-radius: 14px;
    margin-bottom: 20px;
}

.title-banner h1 {
    color: white;
    font-size: 30px;
    margin: 0;
    font-weight: 700;
}

.title-banner p {
    color: #DBEAFE;
    font-size: 16px;
    margin-top: 8px;
}

/* Predict Button */
div[data-testid="stHorizontalBlock"] > div:first-child
div[data-testid="stButton"] button {
    background-color: #2563EB !important;
    color: white !important;
    border: 1px solid #1E40AF !important;
    border-radius: 8px;
    font-weight: 700;
}

/* Clear Button */
div[data-testid="stHorizontalBlock"] > div:nth-child(2)
div[data-testid="stButton"] button {
    background-color: #E0E7FF !important;
    color: #1E40AF !important;
    border: 1px solid #6366F1 !important;
    border-radius: 8px;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# App Title
st.markdown("""
<div class="title-banner">
    <h1>📋 Consumer Complaint Classifier</h1>
    <p>
        Automatically classify consumer complaints into relevant
        product categories using Natural Language Processing
        and Deep Learning.
    </p>
</div>
""", unsafe_allow_html=True)


st.divider()

# Load Model and Supporting Files
@st.cache_resource
def load_artifacts():

    model = tf.keras.models.load_model("best_model.keras")

    tokenizer = joblib.load("tokenizer.pkl")

    label_encoder = joblib.load("label_encoder(1).pkl")

    max_len = joblib.load("max_len.pkl")

    return model, tokenizer, label_encoder, max_len


model, tokenizer, label_encoder, max_len = load_artifacts()


# Clear Input Function
def clear_input():

    st.session_state.complaint_text = ""
    st.session_state.pop("prediction_result", None)


# User Input text
complaint = st.text_area(
    "Enter your Complaint Text",
    key="complaint_text",
    height=180,
    placeholder="Describe your consumer complaint here..."
)

# Prediction and Clear Buttons
col1, col2 = st.columns(2)

with col1:

    predict_button = st.button( "🔍 Predict", use_container_width=True)

with col2:

    st.button("🗑️ Clear", use_container_width=True, on_click=clear_input)


# Prediction
if predict_button:

    if complaint.strip() == "":

        st.warning("Please enter a complaint before making a prediction.")

    else:

        # Convert text into numerical sequences
        sequence = tokenizer.texts_to_sequences([complaint])

        # Pad sequences
        padded_sequence = pad_sequences(
            sequence,
            maxlen=max_len,
            padding="post",
            truncating="post"
        )

        # Model prediction
        prediction = model.predict(
            padded_sequence,
            verbose=0
        )

        # Predicted class index
        predicted_index = np.argmax(
            prediction,
            axis=1
        )[0]

        # Decode predicted category
        predicted_category = label_encoder.inverse_transform(
            [predicted_index]
        )[0]

        # Calculate confidence score
        confidence = float(prediction[0][predicted_index]) * 100

        # Save prediction result
        st.session_state.prediction_result = {
            "category": predicted_category,
            "confidence": confidence
        }


# Display Prediction Result
if "prediction_result" in st.session_state:

    result = st.session_state.prediction_result

    display_category = (result['category'].replace("_"," ").title())

    confidence = result["confidence"]
    
    st.info(f"🎯 Predicted Complaint Category: {display_category}")

    st.subheader(f"Confidence Score: {confidence:.2f}%")
