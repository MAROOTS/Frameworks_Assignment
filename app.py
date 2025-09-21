import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import re
from collections import Counter

# Load data (assuming metadata.csv is in the same directory)
@st.cache_data
def load_data():
    df = pd.read_csv('metadata.csv', low_memory=False)
    # Quick clean for demo
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df = df.dropna(subset=['publish_time', 'title'])
    df['year'] = df['publish_time'].dt.year
    df['abstract'] = df['abstract'].fillna('')
    df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()))
    return df

df = load_data()

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Interactive elements
st.header("Filter by Year")
min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))
df_filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Show sample data
st.header("Sample Data")
st.dataframe(df_filtered.head(10))

# Visualizations
st.header("Publications by Year")
year_counts = df_filtered['year'].value_counts().sort_index()
fig1, ax1 = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax1)
ax1.set_title('Publications by Year')
ax1.set_xlabel('Year')
ax1.set_ylabel('Count')
st.pyplot(fig1)

st.header("Top Journals")
top_journals = df_filtered['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, orient='h', ax=ax2)
ax2.set_title('Top 10 Publishing Journals')
ax2.set_xlabel('Count')
ax2.set_ylabel('Journal')
st.pyplot(fig2)

st.header("Word Cloud of Titles")
all_titles = ' '.join(df_filtered['title'])
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)
fig3, ax3 = plt.subplots()
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis('off')
st.pyplot(fig3)

# Additional: Top words
st.header("Top Words in Titles")
def get_word_freq(texts):
    words = ' '.join(texts).lower()
    words = re.findall(r'\w+', words)
    return Counter(words)
top_words = get_word_freq(df_filtered['title']).most_common(10)
st.write(top_words)