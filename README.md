# Consumer_Complaint_Classifier-NLP-_using_BiLSTM


## 📌 Project Overview

The Intelligent Customer Complaint Classification project aims to automate the process of categorizing consumer complaints using Natural Language Processing (NLP) and Deep Learning techniques.

The project uses a BiLSTM model to understand complaint descriptions and predict the relevant product category. An interactive Streamlit application allows users to enter complaint text and receive predictions along with confidence scores.

---

## 🎯 Project Objectives

- Automate consumer complaint classification.

- Perform text cleaning and preprocessing.

- Convert text into numerical sequences using Keras Tokenizer.

- Develop a Deep Learning model using BiLSTM.

- Predict product categories from complaint descriptions.

- Build an interactive Streamlit application for real-time predictions.

--- 

## ⚙️ Project Workflow

┌──────────────────────────────────┐
│     Consumer Complaint Dataset   │
└────────────────┬─────────────────┘
                 ▼
┌──────────────────────────────────┐
│  Exploratory Data Analysis (EDA) │
└────────────────┬─────────────────┘
                 ▼
┌──────────────────────────────────┐
│          Data Cleaning           │
└────────────────┬─────────────────┘
                 ▼
┌──────────────────────────────────┐
│       Text Preprocessing         │
└────────────────┬─────────────────┘
                 ▼
┌──────────────────────────────────┐
│    Tokenization & Padding        │
└────────────────┬─────────────────┘
                 ▼
┌──────────────────────────────────┐
│       BiLSTM Model Building      │
└────────────────┬─────────────────┘
                 ▼
┌──────────────────────────────────┐
│      Model Training & Testing    │
└────────────────┬─────────────────┘
                 ▼
┌──────────────────────────────────┐
│          Model Saving            │
└────────────────┬─────────────────┘
                 ▼
┌──────────────────────────────────┐
│      Streamlit Deployment        │
└──────────────────────────────────┘
