# 📊 Customer Churn Analysis and Prediction

## 🔍 Project Overview
Customer churn is one of the most critical challenges faced by telecommunication companies.  
This project focuses on analyzing customer data and building a Machine Learning model to predict whether a customer is likely to churn (leave the service).

The goal is to help businesses identify at-risk customers early and take proactive steps to improve customer retention.

---

## 🎯 Objectives
- Analyze customer behavior using historical telecom data  
- Preprocess and clean the dataset for Machine Learning  
- Identify key features influencing customer churn  
- Build a predictive binary classification model  
- Evaluate the model using standard performance metrics  

---

## 🗂 Dataset Description
- Dataset: **Telco Customer Churn Dataset**
- Source: Publicly available telecom churn dataset
- Target Variable: **Churn**
  - 0 → Customer did not churn  
  - 1 → Customer churned  

### Key Features:
- Gender  
- SeniorCitizen  
- Partner  
- Dependents  
- Tenure  
- Contract Type  
- Monthly Charges  
- Total Charges  
- Payment Method  
- Internet Service  

---

## ⚙️ Technologies & Tools Used
- **Python**
- **Pandas**
- **NumPy**
- **Scikit-learn**
- **PyCharm IDE**

---

## 🧠 Project Workflow

### 1️⃣ Data Loading
- Loaded the dataset using Pandas
- Removed unnecessary columns like customer ID

### 2️⃣ Data Preprocessing
- Handled missing values using statistical methods
- Converted categorical variables into numerical format using Label Encoding
- Ensured the dataset was machine learning ready

### 3️⃣ Feature Selection
- Selected relevant features based on domain knowledge
- Identified attributes influencing customer churn such as contract type, tenure, and monthly charges

### 4️⃣ Data Splitting
- Split the dataset into:
  - 80% Training data
  - 20% Testing data

### 5️⃣ Model Selection & Training
- Used **Logistic Regression**, a binary classification algorithm
- Trained the model using the training dataset

### 6️⃣ Model Evaluation
The model was evaluated using:
- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC Score

---

## 📈 Results & Insights
- Customers with **month-to-month contracts** showed higher churn rates  
- Higher **monthly charges** increased churn probability  
- Customers with **longer tenure** were more likely to stay  

The Logistic Regression model successfully identified churn patterns and provided meaningful insights into customer behavior.

---

## 📌 Conclusion
This project demonstrates the complete end-to-end Machine Learning pipeline — from data preprocessing to model evaluation.  
It highlights how machine learning can be applied to real-world business problems to support data-driven decision-making.

---

## 🚀 Future Improvements
- Use advanced models like Random Forest or Gradient Boosting  
- Perform hyperparameter tuning  
- Handle class imbalance using resampling techniques  
- Deploy the model using Flask or Streamlit  

---

## 🙌 Acknowledgements
This project was completed as part of an internship at **SaiKet Systems**.  
Grateful for the opportunity to gain hands-on experience and apply machine learning concepts to real-world data.

---

## 📎 Author
**Swetha**  
Machine Learning Intern  
