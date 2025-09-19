import pandas as pd
import os
# Making sure the data directory exists

BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # project root
DATA_PATH = os.path.join(BASE_DIR, "data", "metadata.csv")

# Part 1 : Data Loading and Basic exploration
print("PART ONE : DATA LOADING AND BASIC EXPLORATION\n")

# step 1 : Loading the dataset
df = pd.read_csv(DATA_PATH, nrows=10000, low_memory=False)

# step 2 : Basic info
print("Rows, columns : ", df.shape)
print("\nData type of each column :")
print(df.dtypes)

# step 3 : Check first few rows
print("\n The first few rows of this dataset are : ")
print(df.head())

# step 4 : Compute basic statistics

print("\nBasic statistics including count, mean, etc: ")
print(df.describe())

# step 5 : check missing values in important colums

important_cols = ['title', 'abstract', 'journal', 'publish_time']
missing_counts = df[important_cols].isnull().sum()
print("\nMissing values in important columns : ")
print(missing_counts)

# Part 2 : Data cleaning and preparation

print("\nPART TWO : DATA CLEANING AND PREPARATION\n")

#  Step 1 : Identifying colums with missing values
print("\nMissing values per column before cleaning")
print(df.isnull().sum())

# Step 2 : Cleaning the dataset by either filling or dropping columns depending on the percent of missing values (50%)
threshold = 0.5

for col in df.columns:
    missing_ratio = df[col].isnull().mean()
    if missing_ratio > threshold:
        df = df.drop(columns=[col])
    else:
        df[col] = df[col].fillna(f'No {col}')
# Step 3 : Printing cleaned dataset
print("\nMissing values per column after cleaning")
print(df.isnull().sum())

# Preparing data for analysis

# step 4 : creating a column for abstract word count

df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# step 5 : creating a column for title word count
df['title_word_count'] = df['title'].fillna("").apply(lambda x: len(x.split()))
# step 6 : converting date columns to dateTime columns
df['publish_time'] = pd.to_datetime(df['publish_time'], errors="coerce")

# step 7 : Extract year for time based analysis
df['year'] = df["publish_time"].dt.year.astype('Int64')

# PART 3 : Data Analysis and Visualization

# Performing basic analysis

# Counting papers published per year
papers_per_year = df['year'].value_counts().sort_index()
print("\nPapers published for each year : ")
print(papers_per_year)

# Identifying top journals publishing COVID-19 research
top_journals = df['journal'].value_counts().head(10)
print("\nTop Journals publishing COVID-19 research are : ")
print(top_journals)

# Finding the most frequent words in titles using simple word frequency
from collections import Counter
import re

# Taking all titles
titles = df['title']
# Combining data into one big string 
all_text = " ".join(titles)
# Remove punctuation and make lowercase
all_text = re.sub(r"[^a-zA-Z\s]", "", all_text).lower()
# Split into words
words = all_text.split()
# count word frequency
word_freq = Counter(words)
# Getting top 20 most frequent words
top_words = word_freq.most_common(20)

print("\nThe most words to appear in the title are : ")
print(top_words)



# To avoid ambiguity, I will continue the data visualisation from a different python file. 
# I will create another csv file that is exactly the same as the csv file we currently have.

# df.to_csv("data/cleaned_metadata.csv", index=False)







