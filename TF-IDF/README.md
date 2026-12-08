# TF-IDF, Cosine Similarity and Sentence Embeddings

## Subject

Generative AI (Gen_AI)

## Aim

To implement TF-IDF vectorization, document retrieval using Cosine Similarity, and sentence embedding generation using a pretrained Sentence Transformer model in Google Colab.

## Objectives

- To understand text representation techniques in Natural Language Processing (NLP).
- To convert textual documents into numerical vectors using TF-IDF.
- To calculate similarity between a user query and documents.
- To retrieve the most relevant document using Cosine Similarity.
- To generate semantic sentence embeddings using Sentence Transformers.
- To understand the differences between keyword-based and semantic text representations.
- To explore the fundamentals of Retrieval-Augmented Generation (RAG).

## Technologies Used

- Python
- Google Colab
- Scikit-learn
- Sentence Transformers
- Hugging Face
- TF-IDF Vectorizer
- Cosine Similarity
- all-MiniLM-L6-v2 pretrained model

## Introduction

Text vectorization is an important technique in Natural Language Processing and Generative AI. It converts textual information into numerical representations that machine learning models can process.

This experiment consists of three implementations:

1. TF-IDF Vectorization
2. Document Retrieval Using TF-IDF and Cosine Similarity
3. Sentence Embedding Generation Using Sentence Transformers

These techniques provide a foundation for information retrieval, semantic search, and Retrieval-Augmented Generation systems.

---

## Program 1: TF-IDF Vectorization

### Description

TF-IDF stands for Term Frequency–Inverse Document Frequency. It measures the importance of a word in a document relative to a collection of documents.

Words that frequently appear in a particular document but occur less frequently across other documents receive higher importance.

### Formula

TF-IDF = Term Frequency × Inverse Document Frequency

### Input Documents

1. Machine learning is a branch of artificial intelligence
2. Deep learning uses neural networks
3. Artificial intelligence includes machine learning
4. Python is used for machine learning
5. Neural networks are useful in deep learning

### Implementation Steps

1. Import TfidfVectorizer from Scikit-learn.
2. Create five sample text documents.
3. Initialize the TF-IDF vectorizer.
4. Convert the documents into numerical vectors using fit_transform().
5. Extract the vocabulary using get_feature_names_out().
6. Display the TF-IDF matrix.
7. Display the individual vector for each document.

### Expected Output

- Vocabulary extracted from the documents.
- TF-IDF matrix containing numerical feature weights.
- Individual TF-IDF vectors for all five documents.
- Higher weights for relatively distinctive terms.
- Zero values for terms absent from a document.

### Workflow

Input Documents → Vocabulary Extraction → TF-IDF Calculation → TF-IDF Matrix → Document Vectors

---

## Program 2: Document Retrieval Using TF-IDF and Cosine Similarity

### Description

This program implements a basic document retrieval system that accepts a search query from the user and identifies the most relevant document using TF-IDF and Cosine Similarity.

Cosine Similarity measures the similarity between two vectors based on the angle between them.

For nonnegative TF-IDF vectors, similarity scores range from 0 to 1.

- 0 indicates no shared weighted terms.
- Values closer to 1 indicate higher similarity.
- 1 indicates identical vector direction.

### Input Documents

1. Python is used for machine learning
2. Java is used for application development
3. Deep learning uses neural networks
4. Python supports artificial intelligence
5. Machine learning algorithms learn from data

### Implementation Steps

1. Import TfidfVectorizer and cosine_similarity.
2. Create a collection of sample documents.
3. Accept a search query from the user.
4. Convert the documents into TF-IDF vectors.
5. Convert the search query into a numerical vector using the same vocabulary.
6. Calculate cosine similarity between the query and each document.
7. Display the similarity scores.
8. Identify the document with the highest similarity score using argmax().
9. Display the most relevant document.

### Sample Input

Enter your search query: artificial intelligence

### Expected Most Relevant Document

Python supports artificial intelligence

### Expected Output

- Similarity scores for all five documents.
- Corresponding document content.
- The most relevant document based on the search query.

### Workflow

User Query → TF-IDF Vectorization → Cosine Similarity Calculation → Highest Similarity Score → Most Relevant Document

---

## Program 3: Sentence Embedding Generation Using Sentence Transformers

### Description

Sentence embeddings are dense numerical vector representations of sentences that capture their semantic meaning.

This program uses the pretrained all-MiniLM-L6-v2 Sentence Transformer model to convert sentences into 384-dimensional embedding vectors.

Unlike TF-IDF, sentence embeddings can represent semantic relationships between words and sentences.

### Model Used

- Model Name: all-MiniLM-L6-v2
- Library: Sentence Transformers
- Embedding Dimension: 384
- Model Type: Pretrained Transformer-based sentence embedding model

### Input Sentences

1. Machine learning is a branch of artificial intelligence
2. Deep learning uses neural networks
3. Python is a popular programming language
4. Artificial intelligence makes machines intelligent
5. Students are learning computer science

### Implementation Steps

1. Import SentenceTransformer from the sentence_transformers library.
2. Load the pretrained all-MiniLM-L6-v2 model.
3. Create five sample sentences.
4. Generate sentence embeddings using model.encode().
5. Display the total number of sentences.
6. Display the dimensions of the embedding matrix.
7. Display the complete embedding vector for each sentence.
8. Display the first five numerical values of each embedding.

### Expected Output

Number of sentences: 5

Embedding dimensions: (5, 384)

The program also displays:

- Complete embedding vectors for all five sentences.
- The first five numerical values of each embedding.
- Dense numerical representations of sentence meaning.

### Workflow

Input Sentences → Pretrained Sentence Transformer → Sentence Encoding → 384-Dimensional Embeddings

---

## Comparison of Techniques

| Feature | TF-IDF | TF-IDF with Cosine Similarity | Sentence Embeddings |
|---|---|---|---|
| Purpose | Text Vectorization | Document Retrieval | Semantic Representation |
| Approach | Statistical | Keyword-Based Similarity | Transformer-Based |
| Vector Type | Sparse | Sparse | Dense |
| Semantic Understanding | Limited | Limited | Supported |
| Pretrained Model | Not Required | Not Required | Required |
| Vector Dimensions | Vocabulary Size | Vocabulary Size | 384 |
| Output | TF-IDF Matrix | Similarity Scores and Best Match | Sentence Embeddings |
| Library | Scikit-learn | Scikit-learn | Sentence Transformers |

## Important Functions Used

| Function | Description |
|---|---|
| TfidfVectorizer() | Initializes the TF-IDF vectorizer |
| fit_transform() | Learns the vocabulary and generates document vectors |
| transform() | Converts a query into a TF-IDF vector |
| get_feature_names_out() | Returns the extracted vocabulary |
| toarray() | Converts a sparse matrix into a dense array |
| cosine_similarity() | Calculates similarity between vectors |
| argmax() | Identifies the index of the highest similarity score |
| SentenceTransformer() | Loads the pretrained sentence embedding model |
| model.encode() | Generates sentence embeddings |
| embeddings.shape | Displays the dimensions of the embedding matrix |

## Applications in Generative AI

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Information Retrieval
- AI Chatbots
- Question Answering Systems
- Document Retrieval
- Recommendation Systems
- Text Classification
- Vector Databases
- Context Retrieval for Large Language Models

## Advantages

- Converts unstructured textual data into numerical representations.
- TF-IDF identifies important keywords in documents.
- Cosine Similarity helps identify relevant documents.
- Sentence embeddings capture semantic relationships.
- Pretrained models reduce the need for training from scratch.
- These techniques provide a foundation for building intelligent retrieval systems.

## Limitations

- TF-IDF does not capture semantic meaning or word order by default.
- Keyword-based retrieval may not recognize synonyms.
- If all similarity scores are zero, the current retrieval program returns the first document.
- Sentence Transformers require additional computational resources.
- Pretrained models require an initial download.
- The third program generates embeddings but does not perform semantic similarity search.

## Installation and Requirements

Install the required Python libraries in Google Colab using the following command:

`!pip install numpy scikit-learn sentence-transformers`

## How to Run in Google Colab

1. Open Google Colab.
2. Create a new Python notebook.
3. Rename the notebook as TF-IDF.ipynb.
4. Install the required libraries.
5. Copy the three Python programs into separate code cells.
6. Execute the first program to generate TF-IDF vectors.
7. Execute the second program and enter a search query.
8. Observe the document similarity scores and the most relevant document.
9. Execute the third program to generate sentence embeddings.
10. Observe the embedding dimensions and numerical vectors.
11. Save the notebook and upload it to GitHub.

## Learning Outcomes

- Understood the working principles of TF-IDF vectorization.
- Learned to convert text documents into numerical vectors.
- Implemented document retrieval using Cosine Similarity.
- Learned to generate sentence embeddings using pretrained Transformer models.
- Understood the differences between sparse and dense vector representations.
- Understood keyword-based retrieval and semantic text representation.
- Gained practical knowledge of text processing techniques used in Generative AI and RAG systems.

## Conclusion

This experiment demonstrates three important text representation and retrieval techniques used in Generative AI.

TF-IDF converts text documents into numerical feature vectors based on word importance. Cosine Similarity measures the relevance between a search query and documents to retrieve the most relevant result. Sentence Transformers generate dense embeddings that capture the semantic meaning of sentences.

Together, these techniques provide a strong foundation for understanding information retrieval, semantic search, vector databases, and Retrieval-Augmented Generation systems.

## References

- https://scikit-learn.org/
- https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html
- https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html
- https://www.sbert.net/
- https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- https://colab.research.google.com/
