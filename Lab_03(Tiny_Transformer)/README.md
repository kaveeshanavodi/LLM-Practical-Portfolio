# Lab 03

## Objective
I explored how a small Transformer model learns patterns in text and generates new sentences. I used the TinyStories dataset to train and evaluate a simple text-generation model.

## Practical Background
I worked on this practical during the lecturer using LabSheet 03 and the lecturer's examples. I reviewed and tested my implementation for my Github Portfolio.

## Implementation
I loaded a small sample of 150 stories from the TinyStories dataset using Hugging Face.

I prepared the story text for training and used a Tiny Transformer model to learn patterns from the data. I trained the model for four epochs and checked both training and validation loss.

Finally, I calculated validation preplexity, generated a short story sample and saved the loss graph in the results folder.

## Results
- Epochs - 4
- Final training loss - 2.658
- Final validation loss - 2.650

The training loss decreased from 3.042 to 2.658, while the validation loss decreased from 3.067 to 2.605.

The model generated a short text sample, but some words were unclear. I included the saved training and validation loss plot in the results folder.

## Challenges & Observations
While preparing my code, I had problems installing the datasets package because the download timed out. I fixed this and reused an existing Python environment with PyTorch.

I observed that both training and validation loss decreased over the four epochs. However, the generated text was not fully meaningful, so the model still has limitations. 

## Learning Outcomes
I learned how to add a small text dataset, train a Tiny Transformer and compare training and validation loss. I also learned how preplexity and genrated text can help me evaluate a language model.