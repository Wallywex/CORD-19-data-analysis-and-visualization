import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# --- Load Data ---
@st.cache_data
def load_data():
    df = pd.read_csv("data/cleaned_metadata.csv", parse_dates=["publish_time"])
    return df

df = load_data()

# Title of the app. The emoji is to give it a unique flair
st.title("COVID-19 Research Papers Dashboard 📊 by Olawoyin Olawale")

# Our sidebar filter to demonstrate interactivity
st.sidebar.header("Filters")

# filtering the year using a slider
if df['publish_time'].notna().any():
    min_year = int(df['publish_time'].dt.year.min())
    max_year = int(df['publish_time'].dt.year.max())
    year_range = st.sidebar.slider("Select Year Range", min_year, max_year, (min_year, max_year))
    df = df[(df['publish_time'].dt.year >= year_range[0]) & (df['publish_time'].dt.year <= year_range[1])]

# Journal filter
journals = df['journal'].dropna().unique()
selected_journal = st.sidebar.selectbox("Select Journal", options=["All"] + list(journals))
if selected_journal != "All":
    df = df[df['journal'] == selected_journal]

# Basic Info 
st.subheader("Dataset Overview")
st.write(df.head())
st.write(f"Total Rows: {df.shape[0]}, Total Columns: {df.shape[1]}")

# Publications over time
st.subheader("Number of Publications Over Time")
if not df.empty:
    pubs_per_year = df['publish_time'].dt.year.value_counts().sort_index()

    fig, ax = plt.subplots()
    pubs_per_year.plot(kind='bar', ax=ax, color="skyblue")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Publications")
    st.pyplot(fig)
else:
    st.warning("No data available for the selected filters.")

# Top Journals
st.subheader("Top Journals Publishing COVID-19 Research")
top_n = st.slider("Select how many top journals to display:", 5, 20, 10)
top_journals = df['journal'].value_counts().head(top_n)

fig, ax = plt.subplots()
top_journals.plot(kind='bar', ax=ax, color="orange")
ax.set_xlabel("Journal")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

#  Word Cloud from Titles
st.subheader("Word Cloud of Research Titles")
if not df.empty:
    text = " ".join(df["title"].dropna().astype(str))
    wc = WordCloud(width=800, height=400, background_color="white").generate(text)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)
else:
    st.warning("No titles available for word cloud.")
# To download in csv format
st.download_button("Download filtered data", df.to_csv(index=False), "filtered.csv")