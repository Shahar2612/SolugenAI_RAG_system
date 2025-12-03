"""
Sample script to create a small test dataset for the RAG system.
This creates a simple Q&A dataset that you can use for testing.
"""

import csv
import json
from pathlib import Path

# Create data directory if it doesn't exist
data_dir = Path("data")
data_dir.mkdir(exist_ok=True)

# Sample Q&A dataset (very small, < 30k characters)
qa_data = [
  {
    "question": "What is machine learning?",
    "answer": "Machine learning is a subset of artificial intelligence that enables computers to learn and make decisions from data without being explicitly programmed for every task."
  },
  {
    "question": "What is deep learning?",
    "answer": "Deep learning is a subset of machine learning that uses neural networks with multiple layers to learn complex patterns in data. It's inspired by the structure of the human brain."
  },
  {
    "question": "What is natural language processing?",
    "answer": "Natural language processing (NLP) is a branch of AI that helps computers understand, interpret, and generate human language in a valuable way."
  },
  {
    "question": "What is a vector database?",
    "answer": "A vector database is a specialized database designed to store and query high-dimensional vectors efficiently. It's commonly used for similarity search in applications like recommendation systems and RAG."
  },
  {
    "question": "What is RAG?",
    "answer": "RAG stands for Retrieval-Augmented Generation. It's a technique that combines information retrieval with language generation to provide more accurate and contextually relevant responses."
  },
  {
    "question": "What are embeddings?",
    "answer": "Embeddings are numerical representations of text, images, or other data that capture semantic meaning. Similar items have similar embedding vectors, enabling similarity search."
  },
  {
    "question": "What is cosine similarity?",
    "answer": "Cosine similarity is a measure of similarity between two vectors. It calculates the cosine of the angle between vectors, ranging from -1 to 1, where 1 means identical direction."
  },
  {
    "question": "What is chunking in RAG?",
    "answer": "Chunking is the process of breaking down large documents into smaller, manageable pieces. This allows the RAG system to retrieve and process relevant sections more efficiently."
  },
  {
    "question": "What is a transformer model?",
    "answer": "A transformer is a deep learning architecture that uses attention mechanisms to process sequences of data. It's the foundation of many modern NLP models like BERT and GPT."
  },
  {
    "question": "What is fine-tuning?",
    "answer": "Fine-tuning is the process of adapting a pre-trained model to a specific task or dataset by training it further on task-specific data."
  },
  {
    "question": "What is supervised learning?",
    "answer": "Supervised learning is a type of machine learning where the algorithm learns from labeled training data, using input-output pairs to make predictions on new, unseen data."
  },
  {
    "question": "What is unsupervised learning?",
    "answer": "Unsupervised learning is a type of machine learning where the algorithm finds patterns in data without labeled examples, such as clustering or dimensionality reduction."
  },
  {
    "question": "What is reinforcement learning?",
    "answer": "Reinforcement learning is a type of machine learning where an agent learns to make decisions by interacting with an environment and receiving rewards or penalties for its actions."
  },
  {
    "question": "What is a neural network?",
    "answer": "A neural network is a computing system inspired by biological neural networks, consisting of interconnected nodes (neurons) that process information through weighted connections."
  },
  {
    "question": "What is overfitting?",
    "answer": "Overfitting occurs when a model learns the training data too well, including noise and irrelevant patterns, leading to poor performance on new, unseen data."
  },
  {
    "question": "What is cross-validation?",
    "answer": "Cross-validation is a technique used to assess model performance by splitting data into multiple folds, training on some folds and testing on others."
  },
  {
    "question": "What is gradient descent?",
    "answer": "Gradient descent is an optimization algorithm used to minimize a function by iteratively moving in the direction of steepest descent, calculated using gradients."
  },
  {
    "question": "What is a loss function?",
    "answer": "A loss function measures how well a model's predictions match the actual values, providing a metric to optimize during training."
  },
  {
    "question": "What is regularization?",
    "answer": "Regularization is a technique used to prevent overfitting by adding a penalty term to the loss function, encouraging simpler models."
  },
  {
    "question": "What is a convolutional neural network?",
    "answer": "A CNN is a type of neural network designed for processing grid-like data such as images, using convolutional layers to detect features."
  },
  {
    "question": "What is LSTM?",
    "answer": "LSTM (Long Short-Term Memory) is a type of RNN that can learn long-term dependencies using gates to control information flow."
  },
  {
    "question": "What is attention mechanism?",
    "answer": "Attention mechanism allows models to focus on relevant parts of the input when making predictions, improving performance on long sequences."
  },
  {
    "question": "What is BERT?",
    "answer": "BERT (Bidirectional Encoder Representations from Transformers) is a pre-trained language model that reads text bidirectionally for better understanding."
  },
  {
    "question": "What is GPT?",
    "answer": "GPT (Generative Pre-trained Transformer) is a language model that generates human-like text by predicting the next word in a sequence."
  },
  {
    "question": "What is transfer learning?",
    "answer": "Transfer learning is a technique where knowledge gained from solving one problem is applied to a different but related problem."
  },
  {
    "question": "What is tokenization?",
    "answer": "Tokenization is the process of breaking text into smaller units (tokens) such as words or subwords for processing by language models."
  },
  {
    "question": "What is Word2Vec?",
    "answer": "Word2Vec is a technique for learning word embeddings by predicting words in context using neural networks."
  },
  {
    "question": "What is a hyperparameter?",
    "answer": "A hyperparameter is a configuration setting that controls the learning process, such as learning rate or number of layers, set before training."
  },
  {
    "question": "What is feature engineering?",
    "answer": "Feature engineering is the process of creating new features or transforming existing ones to improve model performance."
  },
  {
    "question": "What is clustering?",
    "answer": "Clustering is an unsupervised learning technique that groups similar data points together without labeled examples."
  }
]

# Save as CSV
csv_path = data_dir / "sample_qa.csv"
with open(csv_path, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['question', 'answer'])
    writer.writeheader()
    writer.writerows(qa_data)

print(f"Created CSV dataset: {csv_path}")

# Save as JSON
json_path = data_dir / "sample_qa.json"
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(qa_data, f, indent=2, ensure_ascii=False)

print(f"Created JSON dataset: {json_path}")

# Calculate total characters
total_chars = sum(len(item['question']) + len(item['answer']) for item in qa_data)
print(f"\nTotal characters: {total_chars}")
print(f"Dataset size: {len(qa_data)} items")

