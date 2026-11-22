# Lab 05 - Part 1

## Objective
I explored how Retieval-Augmented Generation(RAG) can answer university-related questions from uploaded PDF documents.

## Practical Background
I followed Labsheet 05 and used Ollama, LangChain, ChromaDB and Streamlit to test a local university document assistant. I used the lecturer-provided NSBM Computing Awards Handbook as the main reference PDF.

## Implementation
I used ingest.py to extract PDF text, split it into chunks and store embeddings in ChromaDB using qwen3-embedding:0.6b. I used rag_pipeline.py to retrieve relavant chunks and generate answers with llama3.2:3b. I ran app.py to provide a Streamlit chat interface with PDF uploads and source references.

## Results
- The assistant correctly listed the five UGC-approved computing degrees in the handbook.
- It corretly answered that BSc(Honors) in Computer Science takes four years.
- It stated that the uploaded document did not contain information about today's weather.
- Uploading the same PDF again displayed Already indexed, while the stored PDF count remained at one.

I saved application screenshots as evidence in the screenshots folder. The code supports multiple PDF uploads, but retrieval across two different PDFs has not yet been tested.

## Challenges & Observations
I observed that using retrieved document content helped the model provide relevant answers with source references. The duplicate-document check also prevented the same PDF from being indexed again. I still need to test retrieval using different uploaded PDFs.

## Learning Outcomes
I learned how PDF ingestion, text chunking, embeddings, vector search and an LLM work together in a basic RAG application. I also learned how to test answers against a source document and identity questions outside the avaibale information.