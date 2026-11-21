# Lab 04

## Objective
I explore how to fine-tune a pre-trained language model using LoRA to answer questions about a fictional statioery shop called Campus Essentials.

## Practical Background
I followed LabSheet 04 and used Google Colab with a T4 GPU. LoRA allows a model to be adapted without updating all its original parameters.

## Implementation
- Prepared 40 Q&A pairs and later expanded the dataset to 60 pairs.
- Loaded the Qwen2.5-0.5B-Instruct model and formatted the dataset.
- Trained the model using LoRA and SFTTrainer with a rank of 8 and a learning rate of 0.0002.
- Compared model responses using five test questions and reference answers.

## Results
- Initial experiment(2 epochs): Training loss decreased from 4.361 to 2.037.
- Improved experiment(4 epochs): Training loss decreased from 4.093 to 1.004.
- Both fine-tuned models achieved 20% accuracy(1 out of 5 fully correct answers).

The improved model produced shorter answers but still made mistakes in shop opening hours, discount and delivery fees.

## Challenges & Observations
I resolved a package compatibility issue by removing the conflicting torchao package. Although increasing the dataset size and training epochs reduced the loss, factual accuracy did not improve on the five test questions. A larger evaluation set would help assess the model more reliably.

## Learning Outcomes
I learned how to prepare a custom dataset, fine-tune a model using LoRA, monitor training loss and evaluate generated answers. I also leanred that lower training loss does not always mean better factual accuracy.