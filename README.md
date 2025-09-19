# Report on COVID-19 Research Analysis

## Findings

* **Publication Trends**: Most papers were published in 2020, showing the peak of COVID-19 research efforts.
* **Top Journals**: Journals such as *Respiratory Research*, *Retrovirology*, and *PLOS Biology* published a high number of articles.
* **Word Frequency**: Common research focus terms included “COVID”, “SARS-CoV-2”, “infection”, and “health”.
* **Word Cloud**: Visualization highlighted the dominance of pandemic-related keywords in research titles.

## Challenges Faced

* Difficulty converting `publish_time` into a clean datetime format and fixing decimal years. This consumed a lot of my time.
* Confusion between `source_x` (always “PMC”) and `journal` (actual journal names).
* Handling stopwords during word frequency analysis to ensure meaningful results.
* Deciding on suitable visualization types (bar vs. line plots) for publication trends.
* Managing workflow between multiple files for analysis and visualization.

## Additional Notes

* In this dataset, the source_x column indicates the repository where the paper was obtained. The entirety of all entries are from PubMed Central (PMC), so the distribution shows one source. This is expected behavior for this version of the CORD-19 dataset.

* For the app, I used Python and Streamlit for the app, pandas for data prep and analysis, and I leaned on code examples and a helper (ChatGPT) to accelerate building. I adapted everything and tested it locally before deploying. I'd appreciate a feedback.

* This project uses the metadata.csv file from the CORD-19 dataset. Due to its large size, it is not included in the repository. Please download it and include it in the data/ folder

