# TF-IDF (Term Frequency – Inverse Document Frequency)

## Aim

To implement TF-IDF vectorization using Python and Scikit-learn to convert textual documents into numerical feature vectors in Google Colab.

## Objectives

- To understand the concept of TF-IDF in Natural Language Processing (NLP).
- To convert textual data into numerical representations.
- To extract important features from text documents.
- To generate and analyze the TF-IDF matrix.
- To understand the importance of words across multiple documents.

## Technologies Used

- Python
- Google Colab
- Scikit-learn
- Natural Language Processing (NLP)
- TfidfVectorizer

## Introduction

TF-IDF stands for Term Frequency–Inverse Document Frequency. It is a statistical technique used in Natural Language Processing to determine the importance of a word in a document relative to a collection of documents.

TF-IDF assigns higher weights to words that are frequent in a particular document but less common across other documents.

## Working Principle

### 1. Term Frequency (TF)

Term Frequency measures how frequently a word occurs in a document.

### 2. Inverse Document Frequency (IDF)

Inverse Document Frequency measures the importance of a word across a collection of documents. Words appearing in fewer documents receive higher IDF values.

### 3. TF-IDF Calculation

TF-IDF = TF × IDF

Scikit-learn's TfidfVectorizer uses smoothed IDF and L2 normalization by default.

## Input Documents

The following five sample documents are used in this experiment:

1. Machine learning is a branch of artificial intelligence
2. Deep learning uses neural networks
3. Artificial intelligence includes machine learning
4. Python is used for machine learning
5. Neural networks are useful in deep learning

## Experimental Procedure

1. Import TfidfVectorizer from sklearn.feature_extraction.text.
2. Create a collection of five sample text documents.
3. Initialize the TF-IDF vectorizer.
4. Apply the fit_transform() method to convert documents into numerical vectors.
5. Display the vocabulary using get_feature_names_out().
6. Display the TF-IDF matrix using toarray().
7. Display the individual TF-IDF vector for each document.
8. Observe and analyze the numerical representations.

## System Workflow

Input Documents → Text Tokenization → Vocabulary Extraction → TF Calculation → IDF Calculation → TF-IDF Matrix → Document Vectors

## Functions Used

| Function | Description |
|---|---|
| TfidfVectorizer() | Initializes the TF-IDF vectorizer |
| fit_transform() | Learns the vocabulary and converts documents into TF-IDF vectors |
| get_feature_names_out() | Returns the extracted vocabulary |
| toarray() | Converts the sparse matrix into a dense numerical array |
| enumerate() | Iterates through documents with their indices |

## Expected Output

- Vocabulary containing unique terms extracted from the documents.
- TF-IDF matrix representing the importance of each term.
- Individual numerical vectors for all five documents.
- Higher weights for relatively distinctive words.
- Zero values for words that are absent from a particular document.

## Applications of TF-IDF

- Information Retrieval
- Search Engines
- Text Classification
- Document Similarity
- Keyword Extraction
- Recommendation Systems
- Retrieval-Augmented Generation (RAG)

## Advantages

- Simple and easy to implement.
- Converts unstructured text into numerical data.
- Identifies important words in documents.
- Reduces the influence of commonly occurring words.
- Useful for machine learning and information retrieval tasks.

## Limitations

- Does not understand the semantic meaning of words.
- Does not consider word order by default.
- Cannot effectively identify synonyms.
- May generate high-dimensional sparse vectors for large datasets.

## How to Run in Google Colab

1. Open Google Colab.
2. Create a new Python notebook.
3. Install Scikit-learn if required using: `!pip install scikit-learn`
4. Copy the Python implementation into a code cell.
5. Execute the code using Shift + Enter.
6. Observe the vocabulary, TF-IDF matrix, and individual document vectors.

## Learning Outcomes

- Understood the working principle of TF-IDF.
- Learned how to extract features from textual data.
- Implemented text vectorization using Scikit-learn.
- Understood vocabulary extraction and numerical document representation.
- Gained practical knowledge of text preprocessing in NLP and Generative AI.

## Conclusion

This experiment demonstrates the implementation of TF-IDF using Scikit-learn in Google Colab. TF-IDF converts textual documents into numerical feature vectors based on the importance of words across a collection of documents. This technique is useful in Natural Language Processing, information retrieval, document similarity, and machine learning applications.

## References

- https://scikit-learn.org/
- https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html
- https://colab.research.google.com/
