# Lab 03

## Objective
I explored how a small Transformer model learns patterns in text and generates new sentences. I used the TinyStories dataset to train and evaluate a simple text-generation model.

## Practical Background
I worked on this practical during the lecturer using LabSheet 03 and the lecturer's examples. I reviewed and tested my implementation for my Github Portfolio.

## Implementation
I loaded a small sample of 150 stories from the TinyStories dataset using Hugging Face.

I prepared the story text for training and used a Tiny Transformer model to learn patterns from the data. I trained the model using PyTorch and checked both training and validation loss.

I first trained the model for 4 epochs and then increased the training to 6 epochs to compare the results.

Finally, I calculated validation preplexity, generated a short story sample and saved the loss graph in the results folder.

## Results
- Epochs - 4
- Final training loss - 2.658
- Final validation loss - 2.650
- Validation perplexity - 14.15

- Epochs - 6
- Final training loss - 2.496
- Final validation loss - 2.567
- Validation perplexity - 13.03

The training and validation loss decreased in both experiments. Increasesing the number of epochsimproved the validation loss and perplexity.

However, the generated text still contained unclear words and did not not form a fully meaning story.

I included the baseline and updated loss graphs, generated text samples and model configurations in the result folder.

## Challenges & Observations
While preparing my code, I had problems installing the datasets package because the download timed out. I fixed this and reused an existing Python environment with PyTorch.

I also experienced connection timeouts while loading TinyStories from Hugging Face, but the dataset eventually loaded successfully.

I observed that training for more epochs reduced the model's loss. However, the generated text was still difficult to understand. I learned that more training alone does not gurantee meaningful text generation, and the model may need more training data or further improvements.

## Learning Outcomes
I learned how to add a small text dataset, train a Tiny Transformer and compare training and validation loss. 

I also learned how preplexity and genrated text can help me evaluate a language model. By comparing two training experiments, i understood how changing the number of epochs can affect model performance.