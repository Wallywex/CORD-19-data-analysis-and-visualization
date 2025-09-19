import pandas as pd
import matplotlib.pyplot as plt
import os
# Making sure the data directory exists
BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # project root
DATA_PATH = os.path.join(BASE_DIR, "data", "metadata.csv")
from wordcloud import WordCloud, STOPWORDS
df = pd.read_csv(DATA_PATH, nrows=10000)

# Converting from string to dateTime format
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extracting year
df['year'] = df["publish_time"].dt.year.astype('Int64')

# Plotting number of publications over time

pubs_per_year = df['year'].dropna().astype(int).value_counts().sort_index()

plt.figure(figsize=(10,6))
plt.plot(pubs_per_year.index, pubs_per_year.values)
plt.title('Number of Publications Over Time')
plt.xlabel('Year')
plt.ylabel('Number of Publications')
plt.grid(True)
plt.show()

# Bar chart showing top 10 journals
plt.figure(figsize=(10,6))
top_journals = df['journal'].value_counts().head(10)
plt.bar(top_journals.index, top_journals.values)
plt.xticks(rotation = 75, ha = "right")
plt.title("Top 10 Journals publishing COVID-19 research")
plt.xlabel("Journal")
plt.ylabel("Number of papers")
plt.show()

# Generating a word cloud of paper titles

# Combining all titles into one string
text = " ".join(df['title'].astype(str))
# Adding custom stopwords if needed
stopwords = set(STOPWORDS)
stopwords.update(["COVID", "19"]) # example : Removing words that are too common in the set

# creating the word cloud
wordcloud = WordCloud (
    width = 800,
    height = 400,
    background_color = "white",
    stopwords = stopwords,
    colormap = "viridis"
).generate(text)

# To display the word cloud

plt.figure(figsize=(10,6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud Of Research Titles")
plt.show()

# Plotting distribution of paper counts by source

source_counts = df['source_x'].value_counts().head(10)

plt.figure(figsize=(8,6))
source_counts.plot(kind="bar")
plt.title("Distribution of paper counts by source")
plt.xlabel("Source")
plt.ylabel("Number of papers")
plt.xticks(rotation = 45, ha = "right")
plt.show()