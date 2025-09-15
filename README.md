# 📊 CORD-19 Research Data Analysis (Sample Subset)

This project is a beginner-friendly exploration of the **CORD-19 dataset** using Python and Streamlit.  
Instead of the full Kaggle `metadata.csv` (which is very large), a **smaller sample file** is used for analysis.

---

## 🚀 Project Overview
The project demonstrates a complete data analysis workflow:
1. **Data Loading & Exploration** – Load the dataset and inspect basic structure  
2. **Data Cleaning & Preparation** – Handle missing values, convert dates, create new columns  
3. **Analysis & Visualization** – Publications per year, word frequency, word cloud, top journals  
4. **Streamlit Application** – Interactive app to explore and visualize the dataset  

---

## 📂 Dataset

For this assignment, the dataset has been reduced to a **sample file** from the CORD-19 collection.  
Examples of files used:  

- `Diagnosing SARS-COV-2 with Nucleic-acid based tech.csv`  
- `Diagnosing SARS-COV-2 with antibodies.csv`  

📌 These were **renamed to `metadata.csv`** so the code works consistently.  

Using a smaller file makes the project lighter and easier to run in **Termux** or limited environments,  
while still demonstrating the **data science workflow**.

---

## 🛠️ Tools & Libraries
- **Python 3.7+**
- **pandas** – data manipulation  
- **matplotlib** & **seaborn** – visualizations  
- **wordcloud** – generate word clouds  
- **Streamlit** – interactive web application  

Install with:

```bash
pip install pandas matplotlib seaborn wordcloud streamlit
