import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

st.title("📊 CORD-19 Research Data Explorer (Sample Subset)")

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("metadata.csv")

df = load_data()

st.write("### Dataset Preview")
st.dataframe(df.head())

# Data cleaning
if 'publish_time' in df.columns:
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
else:
    df['year'] = None

if 'abstract' in df.columns:
    df['abstract_word_count'] = df['abstract'].astype(str).apply(lambda x: len(x.split()))
else:
    df['abstract_word_count'] = 0

# Filter rows with title
df_clean = df.dropna(subset=['title']) if 'title' in df.columns else df.copy()

# Sidebar filters
if 'year' in df_clean.columns and df_clean['year'].notnull().any():
    years = df_clean['year'].dropna().unique()
    year_filter = st.sidebar.multiselect("Filter by Year", sorted(years))
    if year_filter:
        df_clean = df_clean[df_clean['year'].isin(year_filter)]

# Publications by year
st.write("### Publications by Year")
if 'year' in df_clean.columns and df_clean['year'].notnull().any():
    year_counts = df_clean['year'].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(10,5))
    sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax)
    ax.set_title("Publications by Year")
    st.pyplot(fig)
else:
    st.info("No publication year data available in this sample.")

# Word cloud of titles
st.write("### Word Cloud of Titles")
if 'title' in df_clean.columns:
    titles = ' '.join(df_clean['title'].dropna().astype(str))
    if titles.strip():
        wordcloud = WordCloud(width=800, height=400, background_color="white").generate(titles)
        fig, ax = plt.subplots(figsize=(12,6))
        ax.imshow(wordcloud, interpolation="bilinear")
        ax.axis("off")
        st.pyplot(fig)
    else:
        st.warning("No titles available for word cloud.")
else:
    st.warning("No title column in this sample dataset.")

# Reflection
st.write("## 📝 Reflection")
st.write(
    """
    Using a **sample metadata.csv** instead of the full CORD-19 dataset makes this assignment
    more manageable in Termux. While the sample has fewer rows and sometimes missing columns,
    the workflow (loading → cleaning → analyzing → visualizing) remains the same and
    demonstrates the core skills required.
    """
)
