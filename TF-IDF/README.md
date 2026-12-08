# Document Retrieval Using TF-IDF and Cosine Similarity

## Subject

Generative AI (Gen_AI)

## Aim

To implement a document retrieval system using TF-IDF vectorization and Cosine Similarity to identify the most relevant document based on a user-provided search query.

## Objectives

- To understand TF-IDF vectorization in Natural Language Processing (NLP).
- To convert textual documents into numerical vectors.
- To accept a search query from the user.
- To calculate cosine similarity between the query and documents.
- To retrieve the most relevant document based on similarity scores.
- To understand the fundamentals of information retrieval in Generative AI.

## Technologies Used

- Python
- Google Colab
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity
- Natural Language Processing (NLP)

## Introduction

Information retrieval is the process of identifying relevant information from a collection of documents based on a user query.

This experiment uses TF-IDF to convert text documents into numerical vectors and Cosine Similarity to measure the similarity between the search query and each document.

The document with the highest similarity score is retrieved as the most relevant document.

## Concepts Used

### 1. TF-IDF

TF-IDF stands for Term Frequency–Inverse Document Frequency. It measures the importance of a word in a document relative to a collection of documents.

**TF-IDF = Term Frequency × Inverse Document Frequency**

### 2. Cosine Similarity

Cosine Similarity measures the similarity between two vectors by calculating the cosine of the angle between them.

For the nonnegative TF-IDF vectors used in this experiment:

- 1 indicates identical vector direction.
- Values closer to 1 indicate higher similarity.
- Values closer to 0 indicate lower similarity.
- 0 indicates no shared weighted terms.

### 3. Document Retrieval

Document retrieval identifies the most relevant document by comparing the search query with all available documents and selecting the document with the highest similarity score.

## Input Documents

The following five documents are used in this experiment:

1. Python is used for machine learning
2. Java is used for application development
3. Deep learning uses neural networks
4. Python supports artificial intelligence
5. Machine learning algorithms learn from data

## Experimental Procedure

1. Import TfidfVectorizer from sklearn.feature_extraction.text.
2. Import cosine_similarity from sklearn.metrics.pairwise.
3. Create a collection of five sample documents.
4. Accept a search query from the user.
5. Initialize the TF-IDF vectorizer.
6. Convert the documents into TF-IDF vectors.
7. Convert the user query into a TF-IDF vector using the same vocabulary.
8. Calculate cosine similarity between the query vector and document vectors.
9. Display the similarity score of each document.
10. Identify and display the document with the highest similarity score.

## System Workflow

Input Documents → User Search Query → TF-IDF Vectorization → Cosine Similarity Calculation → Document Ranking by Score → Most Relevant Document

## Functions Used

| Function | Description |
|---|---|
| TfidfVectorizer() | Initializes the TF-IDF vectorizer |
| input() | Accepts the search query from the user |
| fit_transform() | Converts documents into TF-IDF vectors |
| transform() | Converts the query into a TF-IDF vector |
| cosine_similarity() | Calculates similarity between query and document vectors |
| enumerate() | Iterates through document similarity scores |
| argmax() | Identifies the index of the highest similarity score |

## Sample Input

Enter your search query: artificial intelligence

## Expected Output

The program displays:

- Similarity scores for all five documents.
- Corresponding document content.
- The most relevant document based on the search query.

For the sample query, the expected most relevant document is:

**Python supports artificial intelligence**

## Applications in Generative AI

- Retrieval-Augmented Generation (RAG)
- Information Retrieval Systems
- AI Chatbots
- Document Search Engines
- Question Answering Systems
- Knowledge-Based AI Systems
- Context Retrieval for Large Language Models

## Advantages

- Simple and efficient document retrieval technique.
- Easy to implement using Scikit-learn.
- Converts textual data into numerical representations.
- Identifies relevant documents based on keyword similarity.
- Useful as a baseline retrieval method in RAG systems.

## Limitations

- Does not understand the semantic meaning of words.
- Cannot effectively identify synonyms.
- Does not consider word order by default.
- Depends on matching words between the query and documents.
- If all similarity scores are zero, the current implementation returns the first document even though no relevant match exists.

## How to Run in Google Colab

1. Open Google Colab.
2. Create a new Python notebook.
3. Rename the notebook as TF_IDF_Cosine_Similarity.ipynb.
4. Install Scikit-learn if required using: `!pip install scikit-learn`
5. Copy the Python program into a code cell.
6. Execute the code using Shift + Enter.
7. Enter a search query when prompted.
8. Observe the similarity scores and the most relevant document.

## Learning Outcomes

- Understood the working principles of TF-IDF and Cosine Similarity.
- Learned to convert text documents and queries into numerical vectors.
- Implemented a basic document retrieval system.
- Understood document similarity and relevance scoring.
- Gained practical knowledge of retrieval techniques used in Generative AI and RAG systems.

## Conclusion

This experiment demonstrates document retrieval using TF-IDF vectorization and Cosine Similarity in Google Colab. The system converts documents and user queries into numerical vectors, calculates similarity scores, and retrieves the document with the highest similarity score.

This technique provides a foundation for understanding information retrieval, search engines, and Retrieval-Augmented Generation (RAG) in Generative AI.

## References

- https://scikit-learn.org/
- https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html
- https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html
- https://colab.research.google.com/
