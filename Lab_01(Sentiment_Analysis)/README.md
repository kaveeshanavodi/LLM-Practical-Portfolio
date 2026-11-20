# Lab 01 

## Objective
I explored sentiment analysis using traditional machine learning. I used text preprocessing, Bag-of-Words and Logistic Regression to classify sentences as positive or negative. 

## Practical background 
I worked on this practical during the lecture using labsheet 01 and the lecturer's examples. I am reviewing and testing my implementation before I upload it to Github.

## Dataset
I used three datasets from the Sentiment Labelled Sentences collection:

- Amazon product reviews - 1000 sentences
- IMDB movie reviews - 1000 sentences
- Yelp resturant reviews - 1000 sentences

I combined 3000 sentences and remove 17 duplicate records. I used the remaining 2983 sentences for this practical.

## Implementation
I loaded the datasets using Pandas & checked the text by converting it to lowercase and removing unnecessary characters.

I explored common words in positive and negative sentences. I then converted the text into numerical features using Bag-of-Words.

I split the dataset into 80% training and 20% testing data and trained a Logistic Regression model.

Finally, I evaluated the model using accuracy, precision, recall and F1-score. I also tested the model with example sentences.

## Results
- Accuracy  -  81.24%
- Precision -  82.98%
- Recall    -  78.52%
- F1 score  -  80.69%

The model achieved 81.24% accuracy on the test data. It also predicted the expected sentiment lables for the three example sentences I tested.

I included screenshots of the evaluation metrics and sentiment predictions in the screenshots folder.

## Challenges & Observations
While preparing my code, I corrected small syntax & import errors. I also fixed a dataset-loading issue to ensure that all 3000 sentences were included.

I observed that the model could identify positive and negative sentiments with reasonable accuracy. However, I understand that Bag-of-Words does not fully capture word order or context, so the model may misclassify some sentences.

## Learning Outcomes
I learned how text preprocessing & Bag-of-Words turn reviews into features that a classifier can use. I also learned why I should check precision, recall and F1-score instead of relying only on accuracy.

## References
- Lecturer-provided Lab sheet 01 and Python examples.
- Sentiment Lablled Sentences dataset.