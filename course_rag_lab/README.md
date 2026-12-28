# Course Material RAG Lab – Retrieval-Augmented Generation

## Aim

To design and implement a Retrieval-Augmented Generation (RAG) system using course materials and evaluate different information retrieval techniques, document chunking strategies, vector indexing methods and retrieval performance metrics.

## Objectives

- Understand the fundamentals of Retrieval-Augmented Generation (RAG).
- Implement and compare different information retrieval techniques.
- Generate semantic embeddings using Sentence Transformers.
- Perform document cleaning and chunking.
- Store document chunks and metadata in MongoDB.
- Implement vector indexing using ChromaDB.
- Evaluate retrieval performance using Hit Rate@K and MRR.
- Develop a RAG-based API using FastAPI.
- Generate responses with source citations.

## Technologies Used

- Python
- Sentence Transformers
- Scikit-learn
- NumPy
- TF-IDF
- BM25
- MongoDB
- PyMongo
- ChromaDB
- FastAPI
- Uvicorn
- Ollama
- Visual Studio Code
- Git and GitHub

## Model Used

| Parameter | Description |
|-----------|-------------|
| Embedding Model | all-MiniLM-L6-v2 |
| Embedding Dimension | 384 |
| Vector Database | ChromaDB |
| Document Database | MongoDB |
| Generation Model | Llama 3.2 through Ollama (Optional) |
| API Framework | FastAPI |
| Similarity Measure | Cosine Similarity |

## Theory

### Retrieval-Augmented Generation (RAG)

Retrieval-Augmented Generation is an approach that combines information retrieval with natural language generation.

A RAG system retrieves relevant information from a collection of documents and provides it as context to a language model for generating responses.

The main stages of a RAG system include:

1. Document loading
2. Text preprocessing
3. Document chunking
4. Embedding generation
5. Vector indexing
6. Information retrieval
7. Context construction
8. Answer generation
9. Source citation

## RAG Architecture

```text
             Course Documents
                    |
                    v
              Text Cleaning
                    |
                    v
            Document Chunking
                    |
                    v
           Embedding Generation
                    |
                    v
              Vector Index
                    |
                    v
User Query ---> Information Retrieval
                    |
                    v
            Context Construction
                    |
                    v
              Language Model
                    |
                    v
          Answer with Citations
```

This diagram represents the general RAG architecture. The individual laboratory experiments demonstrate different components of this pipeline.

## Project Structure

```text
course_rag_lab/
│
├── data/
│   ├── information_retrieval.txt
│   ├── rag_basics.txt
│   └── transformers.txt
│
├── main.py
├── requirements.txt
└── README.md
```

## File Description

| File | Description |
|------|-------------|
| main.py | Main Python program containing all five experiments |
| requirements.txt | Required Python libraries |
| information_retrieval.txt | Course material related to information retrieval techniques |
| rag_basics.txt | Fundamentals of Retrieval-Augmented Generation |
| transformers.txt | Transformer architecture and attention mechanisms |
| README.md | Project documentation |

## Requirements

```txt
sentence-transformers
scikit-learn
rank-bm25
numpy
pymongo
chromadb
requests
fastapi
uvicorn
```

## Installation and Execution

### Step 1: Navigate to the Project Directory

```bash
cd course_rag_lab
```

### Step 2: Install Required Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Configure MongoDB

Install and start MongoDB Community Server.

Default connection:

```text
mongodb://localhost:27017/
```

Database configuration:

```text
Database Name: course_rag_lab
Collection Name: course_chunks
```

### Step 4: Run the Program

```bash
python main.py
```

### Step 5: Select an Experiment

```text
========== COURSE MATERIAL RAG LAB ==========

1. Compare Sentence Transformers, TF-IDF and BM25
2. Ingestion pipeline and MongoDB storage
3. Chroma indexing: HNSW recall and latency
4. Evaluate Hit Rate@K and MRR
5. Start RAG API with citations
0. Exit

Enter your choice:
```

---

# Experiment 1 – Comparison of Sentence Transformers, TF-IDF and BM25

## Aim

To implement and compare semantic and keyword-based information retrieval techniques using course documents.

## Theory

### 1. Sentence Transformers

Sentence Transformers generate dense numerical representations of sentences and documents.

They capture semantic relationships between text passages and help retrieve documents with similar meanings.

### 2. TF-IDF

TF-IDF stands for Term Frequency–Inverse Document Frequency.

It measures the importance of a word in a document relative to a collection of documents.

$$
TFIDF(t,d) = TF(t,d) \times IDF(t)
$$

Where:

- TF represents Term Frequency.
- IDF represents Inverse Document Frequency.

### 3. BM25

BM25 is a probabilistic information retrieval ranking algorithm.

It considers:

- Term frequency
- Inverse document frequency
- Document length
- Term frequency saturation

## Algorithm

1. Load all course documents.
2. Clean and preprocess the text.
3. Accept a query from the user.
4. Generate document and query embeddings.
5. Calculate semantic similarity scores.
6. Calculate TF-IDF cosine similarity scores.
7. Calculate BM25 relevance scores.
8. Rank documents according to each retrieval method.
9. Display the results.

## Input

```text
Enter your choice: 1

Enter a course-material query:
What is retrieval augmented generation?
```

## Output

```text
Sentence Transformers results:

rag_basics.txt              | score = 0.5638
information_retrieval.txt   | score = 0.4087
transformers.txt            | score = 0.2740

TF-IDF results:

rag_basics.txt              | score = 0.2199
information_retrieval.txt   | score = 0.1152
transformers.txt            | score = 0.0517

BM25 results:

rag_basics.txt              | score = 0.6160
information_retrieval.txt   | score = 0.1404
transformers.txt            | score = 0.0611
```

## Observation Table

| Document | Sentence Transformers | TF-IDF | BM25 |
|----------|-----------------------|--------|------|
| rag_basics.txt | 0.5638 | 0.2199 | 0.6160 |
| information_retrieval.txt | 0.4087 | 0.1152 | 0.1404 |
| transformers.txt | 0.2740 | 0.0517 | 0.0611 |

## Result

All three retrieval techniques successfully identified `rag_basics.txt` as the most relevant document for the given query.

The ranking was consistent across the three techniques. Their numerical scores use different scales and should be interpreted within each method.

---

# Experiment 2 – Document Ingestion, Chunking and MongoDB Storage

## Aim

To implement a document ingestion pipeline that cleans course documents, divides them into smaller chunks and stores them in MongoDB along with metadata.

## Theory

### Document Chunking

Document chunking is the process of dividing large documents into smaller, manageable text passages.

Chunking helps retrieve specific portions of documents and reduces the amount of irrelevant context provided to a language model.

### Overlapping

Overlapping preserves common words between consecutive chunks to maintain contextual continuity.

### MongoDB

MongoDB is a NoSQL database that stores information in flexible document-based structures.

It is used in this experiment to store text chunks and their associated metadata.

## Configuration

| Parameter | Value |
|-----------|-------|
| Number of Documents | 3 |
| Chunk Size | 120 words |
| Overlap | 30 words |
| Database | course_rag_lab |
| Collection | course_chunks |
| Total Chunks Generated | 6 |

## Metadata Structure

Each chunk contains:

- Unique ID
- Source filename
- Chunk number
- Chunk text

## Algorithm

1. Load course documents from the data folder.
2. Remove unnecessary spaces and unwanted characters.
3. Split documents into overlapping chunks.
4. Generate a unique identifier for each chunk.
5. Attach document metadata.
6. Establish a MongoDB connection.
7. Replace the existing lab collection contents with the generated chunks.
8. Display the number of stored chunks.

## Input

```text
Enter your choice: 2
```

## Output

```text
Created 6 chunks.
Saved 6 chunks in MongoDB.
```

## Result

The document ingestion pipeline successfully processed three course documents and generated six overlapping text chunks.

All six chunks were successfully stored in MongoDB along with their metadata.

> **Note:** Running this experiment again replaces the existing records in the `course_chunks` collection. Use a dedicated lab database.

---

# Experiment 3 – ChromaDB Indexing, HNSW Recall and Latency

## Aim

To implement vector indexing using ChromaDB and compare approximate nearest-neighbor search with exact cosine similarity search.

## Theory

### ChromaDB

ChromaDB is a vector database used to store embeddings, documents and metadata for similarity-based retrieval.

### HNSW

HNSW stands for Hierarchical Navigable Small World.

It is a graph-based algorithm used for approximate nearest-neighbor search in high-dimensional vector spaces.

### Recall@K

Recall@K measures the proportion of exact top-K results retrieved by an approximate search algorithm.

$$
Recall@K = \frac{|ExactTopK \cap ApproximateTopK|}{K}
$$

### Latency

Latency represents the time required to perform a search operation.

It is measured in milliseconds.

## Algorithm

1. Load and preprocess course documents.
2. Generate document chunks.
3. Create embeddings using Sentence Transformers.
4. Initialize a persistent ChromaDB collection.
5. Store embeddings and metadata.
6. Accept a user query.
7. Perform exact cosine similarity search.
8. Perform ChromaDB vector search.
9. Calculate Recall@K.
10. Compare the search execution times.

## Sample Input

```text
Enter your choice: 3

Enter a query for HNSW testing:
What is retrieval augmented generation?
```

## Evaluation Parameters

| Parameter | Description |
|-----------|-------------|
| Exact Search Time | Time taken by exact similarity search |
| Chroma Search Time | Time taken by ChromaDB vector search |
| Recall@3 | Agreement between the top three retrieved results |
| Similarity Metric | Cosine Similarity |
| Indexing Algorithm | HNSW |

## Implementation Status

The ChromaDB indexing and retrieval comparison is implemented in `main.py`.

Local execution could not be verified because Windows Application Control blocked the `rpds` dependency required by ChromaDB. Consequently, recall and latency measurements were not recorded for this experiment.

---

# Experiment 4 – Evaluation of Hit Rate@K and Mean Reciprocal Rank

## Aim

To evaluate the impact of different chunk sizes and retrieval K values on information retrieval performance.

## Theory

### Hit Rate@K

Hit Rate@K measures the proportion of queries for which at least one relevant document appears among the top K retrieved results.

$$
HitRate@K = \frac{Number\ of\ Successful\ Queries}{Total\ Number\ of\ Queries}
$$

### Mean Reciprocal Rank (MRR)

Mean Reciprocal Rank measures the average reciprocal rank of the first relevant document retrieved for each query.

$$
MRR = \frac{1}{N}\sum_{i=1}^{N}\frac{1}{rank_i}
$$

Queries with no relevant result contribute zero to the average.

## Evaluation Dataset

| Query | Expected Source |
|-------|-----------------|
| What is retrieval augmented generation? | rag_basics.txt |
| How does TF-IDF represent documents? | information_retrieval.txt |
| What is multi-head attention? | transformers.txt |

## Experimental Configuration

| Parameter | Values |
|-----------|--------|
| Chunk Sizes | 80, 120, 180 words |
| K Values | 1, 3, 5 |
| Overlap | 20 words |
| Evaluation Queries | 3 |
| Total Configurations | 9 |

## Algorithm

1. Define a set of evaluation queries.
2. Assign relevant source documents to each query.
3. Generate chunks using different chunk sizes.
4. Retrieve the top K relevant chunks.
5. Identify the rank of the first relevant result.
6. Calculate Hit Rate@K.
7. Calculate Mean Reciprocal Rank.
8. Compare all experimental configurations.

## Input

```text
Enter your choice: 4
```

## Output

```text
Chunk size and retrieval-k measurement

Chunk sizes: 80, 120, 180 words
k values: 1, 3, 5

Chunk size = 80
k=1 | Hit Rate@k=1.000 | MRR=1.000
k=3 | Hit Rate@k=1.000 | MRR=1.000
k=5 | Hit Rate@k=1.000 | MRR=1.000

Chunk size = 120
k=1 | Hit Rate@k=1.000 | MRR=1.000
k=3 | Hit Rate@k=1.000 | MRR=1.000
k=5 | Hit Rate@k=1.000 | MRR=1.000

Chunk size = 180
k=1 | Hit Rate@k=1.000 | MRR=1.000
k=3 | Hit Rate@k=1.000 | MRR=1.000
k=5 | Hit Rate@k=1.000 | MRR=1.000
```

## Observation Table

| Chunk Size | K Value | Hit Rate@K | MRR |
|-----------:|--------:|-----------:|----:|
| 80 | 1 | 1.000 | 1.000 |
| 80 | 3 | 1.000 | 1.000 |
| 80 | 5 | 1.000 | 1.000 |
| 120 | 1 | 1.000 | 1.000 |
| 120 | 3 | 1.000 | 1.000 |
| 120 | 5 | 1.000 | 1.000 |
| 180 | 1 | 1.000 | 1.000 |
| 180 | 3 | 1.000 | 1.000 |
| 180 | 5 | 1.000 | 1.000 |

## Result

All nine experimental configurations achieved a Hit Rate@K of 1.000 and an MRR of 1.000.

The relevant source document was retrieved at the first position for every evaluation query.

A larger evaluation dataset would help identify meaningful performance differences between chunk sizes and K values.

---

# Experiment 5 – RAG API with Source Citations Using FastAPI

## Aim

To develop a REST API that retrieves relevant course material and generates answers with source citations using Retrieval-Augmented Generation.

## Theory

### FastAPI

FastAPI is a Python web framework used to develop REST APIs.

It provides automatic API documentation and request validation.

### Grounded Answer Generation

Grounded answer generation uses retrieved documents as context to generate responses supported by the available source material.

### Source Citations

Source citations help users identify the documents and passages retrieved for answering a question.

## API Configuration

| Parameter | Value |
|-----------|-------|
| Framework | FastAPI |
| Server | Uvicorn |
| Request Method | POST |
| Endpoint | /ask |
| Default K | 3 |
| Port | 8000 |
| Response Format | JSON |

## Execution

Select the following menu option:

```text
Enter your choice: 5
```

## Server Output

```text
Starting API at http://127.0.0.1:8000

INFO: Started server process
INFO: Waiting for application startup.
INFO: Application startup complete.
INFO: Uvicorn running on http://127.0.0.1:8000
```

## API Documentation

Open the following URL in a web browser:

```text
http://127.0.0.1:8000/docs
```

Select **POST /ask**, click **Try it out**, enter the request body and click **Execute**.

## Sample Request 1

```json
{
    "question": "What is retrieval augmented generation?",
    "k": 3
}
```

## Sample Response 1

```text
Retrieval augmented generation, commonly called RAG,
is a system that combines information retrieval with
text generation. It first searches a collection of
documents for information related to a user question
and then places the retrieved passages into a context
and sends that context with the question to a language
model to prepare an answer.
```

Retrieved source: `rag_basics.txt`

## Sample Request 2

```json
{
    "question": "What is multi-head attention?",
    "k": 3
}
```

## Sample Response 2

```text
Multi-head attention uses several attention operations
called heads. Each head can learn different relationships
between tokens. The outputs of the heads are combined
and passed through a linear layer.
```

## Source Citations

The first two citations returned for the second request were:

| Citation | Source | Chunk Number |
|----------|--------|-------------:|
| [1] | transformers.txt | 0 |
| [2] | transformers.txt | 1 |

## HTTP Response Status

```text
200 OK
```

## Working Procedure

1. Accept a question through the API.
2. Load and preprocess course documents.
3. Generate embeddings for the document chunks.
4. Retrieve the top K relevant chunks.
5. Construct context from the retrieved passages.
6. Generate an answer using the available context.
7. Attach source citations and chunk numbers.
8. Return the response in JSON format.

The API performs retrieval directly from the course text files using embedding similarity. It can operate independently of MongoDB and ChromaDB.

Ollama is optional. If the local generation service is unavailable, the API returns the retrieved course material.

## Result

The FastAPI-based RAG application successfully processed user questions, retrieved relevant course material and returned answers with source citations.

Both tested API requests returned HTTP status code 200 OK.

---

# Overall Experimental Observations

| Experiment | Description | Status |
|------------|-------------|--------|
| 1 | Sentence Transformers, TF-IDF and BM25 | Successfully executed |
| 2 | Document Chunking and MongoDB Storage | Successfully executed |
| 3 | ChromaDB Indexing and HNSW Evaluation | Implemented, locally unverified |
| 4 | Hit Rate@K and MRR Evaluation | Successfully executed |
| 5 | RAG API with Source Citations | Successfully executed |

## Advantages

- Supports semantic and keyword-based information retrieval.
- Enables document-based question answering.
- Provides source citations for retrieved information.
- Supports reusable document processing.
- Enables quantitative retrieval evaluation.
- Supports integration with local language models.
- Provides interactive API documentation through FastAPI.

## Limitations

- Retrieval quality depends on the available course documents.
- The sample evaluation dataset is small.
- Embedding generation requires computational resources.
- MongoDB must be running for document storage.
- ChromaDB requires compatible and permitted native dependencies.
- The API regenerates document embeddings for each request.
- Answer quality depends on the retrieved context and generation model.

## Applications

- Educational question-answering systems
- AI-powered learning assistants
- Course material search engines
- Document-based chatbots
- Knowledge management systems
- Intelligent information retrieval
- Research and academic assistants

## Learning Outcomes

- Understood the architecture of Retrieval-Augmented Generation.
- Implemented semantic and keyword-based retrieval techniques.
- Generated embeddings using Sentence Transformers.
- Performed document preprocessing and chunking.
- Stored text chunks and metadata in MongoDB.
- Studied ChromaDB vector indexing and HNSW search.
- Evaluated retrieval performance using Hit Rate@K and MRR.
- Developed a REST API using FastAPI.
- Implemented source citations for document-based question answering.

## Conclusion

The Course Material RAG Lab demonstrated the major components of a Retrieval-Augmented Generation system using Python.

Sentence Transformers, TF-IDF and BM25 successfully identified relevant course documents for the sample query. The document ingestion pipeline generated six chunks and stored them in MongoDB.

The retrieval evaluation achieved a Hit Rate@K and Mean Reciprocal Rank of 1.000 across all nine tested configurations on the supplied evaluation dataset.

The FastAPI application successfully returned relevant answers with source citations. ChromaDB indexing was implemented, with local performance measurements remaining pending due to a dependency restriction.

The experiments provided practical knowledge of information retrieval, semantic embeddings, document processing, vector indexing, retrieval evaluation and grounded question answering.

## References

- [Sentence Transformers Documentation](https://www.sbert.net/)
- [Scikit-learn Documentation](https://scikit-learn.org/)
- [MongoDB Documentation](https://www.mongodb.com/docs/)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Ollama Documentation](https://docs.ollama.com/)
- [Hugging Face Embedding Model](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- [Python Documentation](https://docs.python.org/3/)

---

## Author

**Name:** Meghana  
**Registration Number:** 2520030245  
**Subject:** Generative AI  
**Project:** Course Material RAG Lab  
**GitHub:** [meghana0707](https://github.com/meghana0707)
