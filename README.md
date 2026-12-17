# RAG Document Q&A Chatbot

A chatbot that answers questions from your PDF documents and shows the source file and page for every answer.

## Features

- Upload PDFs into the docs folder and ask questions in plain language
- Answers come only from your documents, with source and page number
- Local embeddings and local vector database (ChromaDB)
- Gemini API for writing the final answer
- Simple web interface built with Flask
- Docker support

## Tech Stack

Python, Flask, ChromaDB, sentence-transformers, Google Gemini API, Docker

## How It Works

1. PDFs are read and split into small chunks
2. Each chunk is converted into an embedding and stored in ChromaDB
3. The question is converted into an embedding and the closest chunks are retrieved
4. Gemini writes the answer using only those chunks
5. The answer is shown with its sources

## Setup

1. Clone the repository
2. Create a virtual environment and install packages: pip install -r requirements.txt
3. Copy .env.example to .env and add your Gemini API key
4. Put your PDFs in the docs folder
5. Run ingestion: python rag.py
6. Start the app: python app.py
7. Open http://localhost:5000

## Run with Docker

docker build -t rag-chatbot .
docker run -p 5000:5000 --env-file .env rag-chatbot

## Author

Asad Sattar, Asad AI Solutions