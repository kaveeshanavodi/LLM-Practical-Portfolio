# Lab 01 

## Objective
I explored sentiment analysis using traditional machine learning. I used text preprocessing, Bag-of-Words and Logistic Regression to classify sentences as positive or negative. 

## Practical background 
I worked on this practical during the lecture using labsheet 01 and the lecturer's examples. I am reviewing and testing my implementation before I upload it to Github.

## Implementation
I loaded the datasets using Pandas & checked the text by converting it to lowercase and removing unnecessary characters.

I explored common words in positive and negative sentences. I then converted the text into numerical features using Bag-of-Words and trained a Logistic Regression model. 

Finally, I evaluated the model and tested it with example sentences.

## Results
- Accuracy  -  79.34%
- Precision -  80.07%
- Recall    -  78.62%
- F1 score  -  79.34%

The model correctly classified the three example sentences I tested.

I included screenshots of the dataset processing, evaluation metrics and sentiment predictions in the screenshot folder.

## Challenges & Observations
While preparing my code, I corrected small syntax & import errors. I also used my exsisting Python installation to avoid unnecessary package installations.

I observed that the model could identify positive and negative sentiments in the example sentences. However, I understand that it may not classify every sentence correctly. 

## Learning Outcomes
I learned how text preprocessing & Bag-of-Words turn reviews into features that a classifier can use. I also learned why I should check precision, recall and F1-score instead of relying only on accuracy.