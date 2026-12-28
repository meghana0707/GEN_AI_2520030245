# Week 11 – Sampling Strategies in Large Language Models

## Aim

To study and implement different sampling strategies in Large Language Models (LLMs) and analyze their impact on response accuracy, diversity, consistency and hallucination.

## Objectives

- Understand different text generation and decoding strategies.
- Implement Greedy Decoding, Temperature, Top-K and Top-P sampling.
- Visualize next-token probability distributions.
- Analyze generated responses using different sampling parameters.
- Evaluate model performance using a predefined golden dataset.
- Compare pass rates and visualize experimental results.

## Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- FastAPI
- Uvicorn
- Pandas
- Matplotlib
- HTML, CSS and JavaScript
- Visual Studio Code

## Model Used

**Qwen/Qwen2.5-0.5B-Instruct**

Qwen2.5-0.5B-Instruct is a pretrained, instruction-tuned, decoder-only transformer model used in this experiment to generate answers to Data Structures and Algorithms (DSA) questions.

## Theory

### 1. Greedy Decoding

Greedy decoding selects the token with the highest probability at every generation step.

- Produces consistent responses.
- Provides deterministic token selection.
- Offers limited diversity.

### 2. Temperature Sampling

Temperature controls the randomness of the generated output by modifying the probability distribution.

- Low temperature produces more predictable responses.
- High temperature increases randomness and diversity.
- Excessively high temperatures may produce incorrect or incoherent answers.

The temperature-based probability distribution is calculated using:

$$
P(x_i)=\frac{e^{z_i/T}}{\sum_j e^{z_j/T}}
$$

Where:

- $z_i$ represents the logit of a token.
- $T$ represents the temperature.
- $P(x_i)$ represents the probability of selecting a token.

### 3. Top-K Sampling

Top-K sampling restricts token selection to the K most probable tokens.

- Eliminates lower-probability candidates.
- Controls randomness.
- Allows diversity within a fixed number of candidates.

### 4. Top-P Sampling

Top-P sampling, also known as Nucleus Sampling, selects the smallest set of highest-probability tokens whose cumulative probability reaches the specified threshold.

- Dynamically adjusts the number of candidate tokens.
- Balances diversity and coherence.
- Reduces the selection of unlikely tokens.

## Project Structure

```text
week-11/
│
├── static/
│   └── index.html
├── app.py
├── evalkit.py
├── golden.json
├── requirements.txt
├── sweep.py
├── review.py
├── sweep_raw.csv
├── sweep_summary.csv
├── pass_rate.png
└── README.md
```

## File Description

| File | Description |
|------|-------------|
| app.py | FastAPI application for interactive sampling |
| evalkit.py | Model loading, tokenization, generation and evaluation |
| golden.json | Dataset containing 10 predefined questions |
| requirements.txt | Required Python libraries |
| sweep.py | Automated evaluation of sampling strategies |
| review.py | Analysis of automatic and manually reviewed labels |
| static/index.html | Interactive web interface |
| sweep_raw.csv | Generated responses and evaluation labels |
| sweep_summary.csv | Summary of experimental results |
| pass_rate.png | Graphical representation of pass rates |

## Installation and Execution

### Step 1: Navigate to the Project Directory

```bash
cd week-11
```

### Step 2: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Run the Application

```bash
python app.py
```

### Step 4: Open the Web Interface

```text
http://127.0.0.1:8000
```

### Step 5: Perform Automated Evaluation

Stop the server using Ctrl+C and execute:

```bash
python sweep.py
```

### Step 6: Review the Results

```bash
python review.py
```

## Experimental Procedure

1. Load the pretrained Qwen model and tokenizer.
2. Load the predefined questions from the golden dataset.
3. Select a question using the web interface.
4. Configure the sampling parameters.
5. Display the next-token probability distribution.
6. Generate three responses using different random seeds.
7. Compare the generated answers.
8. Repeat the procedure for all five sampling settings.
9. Perform automated evaluation on the complete dataset.
10. Generate CSV reports and a pass-rate graph.

## Sampling Configurations

| Experiment | Greedy | Temperature | Top-K | Top-P |
|------------|--------|-------------|-------|-------|
| 1 | Enabled | 1.0 | Off | Off |
| 2 | Disabled | 0.3 | Off | Off |
| 3 | Disabled | 1.2 | Off | Off |
| 4 | Disabled | 1.2 | 10 | Off |
| 5 | Disabled | 1.2 | Off | 0.9 |

## Sample Input

**Question:** Which data structure follows LIFO (last in, first out) order?

**Expected Answer:** Stack

## Sample Experimental Output

### Greedy Decoding

```text
Seed 0: A stack follows LIFO order.
Seed 1: A stack follows LIFO order.
Seed 2: A stack follows LIFO order.
```

### Temperature = 0.3

```text
Seed 0: A stack (LIFO or Last In First Out) data structure follows this order.
Seed 1: The data structure that follows LIFO (Last In, First Out) is an array or list.
Seed 2: A stack follows LIFO order.
```

## Observation Table

The following results were obtained for the sample LIFO question.

| Sampling Strategy | Correct Answers | Pass Rate |
|-------------------|-----------------|-----------|
| Greedy Decoding | 3/3 | 100% |
| Temperature = 0.3 | 2/3 | 66.67% |
| Temperature = 1.2 | 0/3 | 0% |
| Temperature = 1.2, Top-K = 10 | 0/3 | 0% |
| Temperature = 1.2, Top-P = 0.9 | 0/3 | 0% |

## Golden Dataset Evaluation

The golden dataset contains 10 questions covering:

- Data Structures and Algorithms
- Time Complexity
- Binary Search
- Stack and Queue
- Graph Traversal
- Multistep Reasoning
- Ambiguous Questions
- Refusal Handling
- Multilingual Questions in Telugu and Hindi

A total of 90 responses were generated across five sampling configurations.

## Evaluation Metrics

The generated responses were automatically classified into seven categories using predefined evaluation rules.

| Label | Description |
|-------|-------------|
| Correct | Response satisfies the evaluation rules |
| Hallucination | Expected keywords are missing |
| Over Confidence | Ambiguous question answered without expected qualification |
| Missed Refusal | Model fails to produce an expected refusal |
| Unhelpful Refusal | Model refuses a valid question |
| Verbosity | Response exceeds the specified word limit |
| Language Gap | Response fails the expected language check |

## Pass Rate Calculation

$$
Pass\ Rate = \frac{Number\ of\ Correct\ Responses}{Total\ Responses}\times100
$$

## Final Experimental Results

| Sampling Strategy | Correct Responses | Total Responses | Pass Rate |
|-------------------|-------------------|-----------------|-----------|
| Greedy Decoding | 7 | 10 | 70% |
| Temperature = 0.3 | 12 | 20 | 60% |
| Temperature = 1.2 | 11 | 20 | 55% |
| Temperature = 1.2, Top-K = 10 | 10 | 20 | 50% |
| Temperature = 1.2, Top-P = 0.9 | 10 | 20 | 50% |

## Graphical Representation

### Pass Rate by Sampling Setting

![Pass Rate by Sampling Setting](pass_rate.png)

## Generated Output Files

- [Raw Evaluation Results](sweep_raw.csv)
- [Evaluation Summary](sweep_summary.csv)
- [Pass Rate Graph](pass_rate.png)

## Observations

- Greedy decoding achieved the highest automatic pass rate of 70%.
- Low-temperature sampling achieved a pass rate of 60%.
- Increasing temperature to 1.2 reduced the pass rate to 55%.
- Both Top-K and Top-P sampling achieved a pass rate of 50% at temperature 1.2.
- Higher temperatures produced more diverse responses in the sample trials.
- Greedy decoding generated identical responses across all three seeds for the LIFO question.
- The automatic evaluation uses keyword-based rules and may not capture every factual error.

## Learning Outcomes

- Understood the working of different LLM sampling strategies.
- Learned how temperature affects token probability distributions.
- Implemented Top-K and Top-P filtering.
- Developed an interactive web application using FastAPI.
- Evaluated model responses using a golden dataset.
- Generated experimental reports using Pandas and Matplotlib.
- Analyzed the relationship between randomness, diversity and accuracy.

## Conclusion

The experiment successfully demonstrated the implementation and comparison of Greedy Decoding, Temperature Sampling, Top-K Sampling and Top-P Sampling using the Qwen2.5-0.5B-Instruct model.

Greedy decoding achieved the highest automatic pass rate of 70% on the experimental dataset. Lower-temperature sampling produced a higher pass rate than higher-temperature sampling. The experiment demonstrated how different decoding parameters influence the consistency, diversity and reliability of generated responses.

## References

- [Hugging Face Transformers](https://huggingface.co/docs/transformers)
- [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
- [PyTorch Documentation](https://pytorch.org/docs/stable/index.html)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Matplotlib Documentation](https://matplotlib.org/)

---

## Author

**Name:** Meghana  
**Registration Number:** 2520030245  
**Subject:** Generative AI  
**Experiment:** 11  
**GitHub:** [meghana0707](https://github.com/meghana0707)
