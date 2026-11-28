# Consumer_Complaint_Classifier-NLP-_using_BiLSTM

An Intelligent Consumer Complaint Classification System built using **Natural Language Processing (NLP), Deep Learning, and Bidirectional Long Short-Term Memory (BiLSTM)** to automatically classify consumer complaints into appropriate product categories.
An interactive Streamlit application allows users to enter complaint text and receive predictions along with confidence scores.

---

## 🎯 Problem Statement

Organizations receive thousands of customer complaints related to different financial products and services. Manually reviewing and categorizing these complaints is time-consuming, inefficient, and prone to human error.

Therefore, an automated system is needed to analyze complaint descriptions and classify them into appropriate product categories.

---

## 🎯 Project Objectives

- Automate consumer complaint classification.
- Perform text cleaning and preprocessing.
- Convert text into numerical sequences using Keras Tokenizer.
- Develop a Deep Learning model using BiLSTM.
- Predict product categories from complaint descriptions.
- Build an interactive Streamlit application for real-time predictions.

--- 
## 📂 Dataset Information

The project uses the **Consumer Financial Protection Bureau (CFPB) Consumer Complaint Dataset**.

| Dataset Details | Description |
|---|---|
| Total Records | 162,421 |
| Data Type | Text Data |
| Input Feature | Complaint Description |
| Target Variable | Product Category |
| Problem Type | Multi-class Classification |

''' 

## ⚙️ Project Workflow
``` 
Consumer Complaint Dataset
          │
          ▼
Exploratory Data Analysis
          │
          ▼
Data Cleaning
          │
          ▼
Text Preprocessing
          │
          ▼
Text Tokenization
          │
          ▼
Sequence Padding
          │
          ▼
BiLSTM Model Building
          │
          ▼
Model Training
          │
          ▼
Model Evaluation
          │
          ▼
Model Saving
          │
          ▼
Streamlit Deployment
```

---

## 🤖 Model Information

The project uses a **Bidirectional Long Short-Term Memory (BiLSTM)** neural network for multi-class text classification.

| Component | Description |
|---|---|
| Model Architecture | Bidirectional LSTM (BiLSTM) |
| Technique | Natural Language Processing |
| Tokenization | Keras Tokenizer |
| Sequence Processing | Sequence Padding |
| Framework | TensorFlow / Keras |
| Task | Multi-class Text Classification |

'''

## 📊 Model Performance

The trained BiLSTM model achieved the following evaluation results:

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 87.89% |
| Precision | 87.77% |
| Recall | 87.89% |
| F1-Score | 87.80% |

'''

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Manipulation and Analysis |
| NumPy | Numerical Operations |
| Scikit-learn | Data Preprocessing and Model Evaluation |
| TensorFlow | Deep Learning Framework |
| Keras | BiLSTM Model Development |
| NLP | Text Processing and Classification |
| Streamlit | Web Application Development |
| Joblib | Saving and Loading Preprocessing Objects |

---

## 📁 Project Structure
```
Consumer_Complaint_Classifier-NLP-_using_BiLSTM/
│
├── app.py
├── best_model.keras
├── tokenizer.pkl
├── label_encoder(1).pkl
├── max_len.pkl
├── requirements.txt
└── README.md
```


## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/user_name/Consumer_Complaint_Classifier-NLP-_using_BiLSTM.git
```

### 2. Navigate to the Project Directory
```bash
cd Consumer_Complaint_Classifier-NLP-_using_BiLSTM
```
### 3. Create a Virtual Environment 
```bash
python -m venv venv
```
Activate the virtual environment.

**Windows:**
```bash
venv\Scripts\activate
```
### 4. Install Dependencies
```bash
pip install -r requirements.txt
```
### 5. Run the Streamlit Application
```bash
streamlit run app.py
```
---
🌐 Application Features

- Enter customer complaint descriptions.
- Automatically classify complaints into product categories.
- Display the predicted category.
- Show prediction confidence scores.
- Interactive and user-friendly Streamlit interface.

---
## 👩‍💻 Author

**Shweta Rani**

Data Science | Python | Machine Learning | Deep Learning | NLP

---
## 🔗 Connect With Me

- **LinkedIn:** [View Project on LinkedIn](YOUR_LINKEDIN_POST_URL)
