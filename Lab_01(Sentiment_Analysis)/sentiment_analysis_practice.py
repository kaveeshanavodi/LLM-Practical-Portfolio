import re
from pathlib import Path
from collections import Counter 
import csv

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Load datasets
DATA_FOLDER = Path(__file__).resolve().parent / "data"
files = [
  "amazon_cells_labelled.txt",
  "imdb_labelled.txt",
  "yelp_labelled.txt"
]

datasets =  []
for filename in files:
    dataset = pd.read_csv(
        DATA_FOLDER / filename,
        sep="\t",
        header=None,
        names=["text", "label"],
        quoting=csv.QUOTE_NONE,
    )
    dataset["source"] = filename.replace("_labelled.txt", "")
    datasets.append(dataset)
    print(filename, "-", len(dataset), "sentences")

reviews = pd.concat(datasets, ignore_index=True)
print("Total sentences before removing duplicates:", len(reviews))
reviews = reviews.drop_duplicates(subset=["text", "label"]).reset_index(drop=True)
print("Total sentences after removing duplicates:", len(reviews))

# Clean the text
def clean_text(sentence):
    sentence = sentence.lower()
    sentence = re.sub(r"[^a-z\s]", " ", sentence)
    return " ".join(sentence.split())


reviews["clean_text"] = reviews["text"].apply(clean_text)
print(reviews[["text", "clean_text"]].head(3))


# Explore positives & negative reviews
print("Positive example:", reviews[reviews["label"] == 1]["text"].iloc[0])
print("Negative example:", reviews[reviews["label"] == 0]["text"].iloc[0])

for label in [0, 1]:
    words = " ".join(reviews[reviews["label"] == label]["clean_text"]).split()
    words = [word for word in words if word not in ENGLISH_STOP_WORDS and len(word) > 2]
    print("Common words for label", label, Counter(words).most_common(10))

# Split the data into training & testing sets
x_train, x_test, y_train, y_test = train_test_split(
    reviews["clean_text"],
    reviews["label"],
    test_size=0.2,
    random_state=42,
    stratify=reviews["label"],
)

# Convert sentences into Bag-of-Words features
vectorizer = CountVectorizer(stop_words="english")
train_bow = vectorizer.fit_transform(x_train)
test_bow = vectorizer.transform(x_test)

# Train the Logistic Regression model
model = LogisticRegression(max_iter=1000)
model.fit(train_bow, y_train)

# Evaluate the model
predictions = model.predict(test_bow)
print("Accuracy:", accuracy_score(y_test, predictions))
print("Precision:", precision_score(y_test, predictions, zero_division=0))
print("Recall:", recall_score(y_test, predictions, zero_division=0))
print("F1 score:", f1_score(y_test, predictions, zero_division=0))

# Try new sentences
new_sentences = [
    "I really enjoyed this movie",
    "The food was terrible",
    "This phone is excellent",
]

for sentence in new_sentences:
    sentence_bow = vectorizer.transform([clean_text(sentence)])
    prediction = model.predict(sentence_bow)[0]
    print("Sentence:", sentence)
    print("Prediction:", "Positive" if prediction == 1 else "Negative")