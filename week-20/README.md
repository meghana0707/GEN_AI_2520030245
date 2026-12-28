# Week 20 – Comparison of Zero-Shot, Few-Shot and Role Prompting Using a Golden Set

## Aim

To implement and compare Zero-Shot, Few-Shot and Role Prompting techniques using the Gemini API and evaluate their performance using a predefined golden dataset.

## Objectives

- Understand different prompt engineering techniques.
- Implement Zero-Shot, Few-Shot and Role Prompting.
- Generate responses using the Gemini API.
- Evaluate generated responses using keyword-based scoring.
- Compare the performance of different prompting techniques.
- Visualize experimental results using bar graphs.
- Implement automatic result storage and evaluation resumption.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- Pandas
- Matplotlib
- Python-dotenv
- JSON
- Visual Studio Code
- Git and GitHub

## Model Used

**Gemini 3.5 Flash Lite**

```text
Model Name: gemini-3.5-flash-lite
Temperature: 0
Total Questions: 30
Prompting Techniques: 3
Total Responses: 90
```

## Theory

### 1. Prompt Engineering

Prompt engineering is the process of designing and optimizing instructions given to Large Language Models (LLMs) to obtain accurate, relevant and meaningful responses.

### 2. Zero-Shot Prompting

Zero-Shot Prompting is a technique in which a language model performs a task without receiving any examples.

The model generates an answer based on its existing knowledge and the provided instructions.

**Example:**

```text
Answer the following question accurately in 1-3 sentences.

Question: What is tokenization in large language models?
```

**Advantages:**

- Simple implementation
- Requires fewer input tokens
- Does not require demonstration examples
- Suitable for straightforward tasks

### 3. Few-Shot Prompting

Few-Shot Prompting provides a small number of examples before presenting the actual question.

These examples help the model understand the expected response format and task requirements.

**Example:**

```text
Example 1:
Question: What is supervised learning?
Answer: Supervised learning is a machine learning
method that uses labelled data.

Example 2:
Question: What is overfitting?
Answer: Overfitting occurs when a model performs
well on training data but poorly on unseen data.

Question: What is tokenization in large language models?
Answer:
```

**Advantages:**

- Provides contextual guidance
- Helps maintain response consistency
- Demonstrates the expected answer format
- Can improve task understanding

### 4. Role Prompting

Role Prompting assigns a specific role or identity to the language model before asking a question.

It guides the model to generate responses from a particular perspective.

**Example:**

```text
You are an expert in Generative AI and Large Language Models.

Answer the following question accurately in 1-3 sentences.

Question: What is tokenization in large language models?
```

**Advantages:**

- Provides role-specific context
- Guides subject-specific responses
- Helps control response style
- Suitable for educational applications

## Project Structure

```text
week-20/
│
├── .env (local only)
├── main.py
├── golden_set.json
├── requirements.txt
├── prompt_comparison.png
├── prompt_comparison_summary.csv
├── prompt_evaluation_results.csv
└── README.md
```

## File Description

| File | Description |
|------|-------------|
| main.py | Main Python program for prompt generation and evaluation |
| .env | Stores the Gemini API key and model configuration locally |
| golden_set.json | Contains 30 predefined questions, expected answers and keywords |
| requirements.txt | Required Python libraries |
| prompt_comparison.png | Graphical comparison of prompting techniques |
| prompt_comparison_summary.csv | Summary of evaluation results |
| prompt_evaluation_results.csv | Detailed generated responses and keyword scores |
| README.md | Project documentation |

## Requirements

```txt
google-genai
python-dotenv
pandas
matplotlib
```

## Installation and Execution

### Step 1: Navigate to the Project Directory

```bash
cd week-20
```

### Step 2: Install Required Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Configure Gemini API Key

Create a `.env` file inside the project directory.

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Obtain an API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Note:** The `.env` file contains sensitive information and must be excluded from GitHub using `.gitignore`.

### Step 4: Execute the Program

```bash
python main.py
```

## Golden Dataset

The golden dataset created during Week 6 is reused in this experiment.

The dataset contains 30 questions related to Generative AI and Large Language Models.

Each question contains:

- Question ID
- Question
- Expected Answer
- Keywords
- Reference Source

### Sample Golden Dataset Entry

```json
{
    "id": "Q001",
    "question": "What is tokenization in large language models?",
    "expected_answer": "Tokenization is the process of splitting input text into smaller units called tokens.",
    "keywords": [
        "splitting",
        "text",
        "tokens"
    ],
    "source": "https://huggingface.co/docs/transformers/en/tokenizer_summary"
}
```

## Algorithm

1. Import the required Python libraries.
2. Load the Gemini API key from the environment file.
3. Initialize the Gemini API client.
4. Load the golden dataset containing 30 questions.
5. Define the Zero-Shot Prompting function.
6. Define the Few-Shot Prompting function.
7. Define the Role Prompting function.
8. Generate responses using the Gemini API.
9. Compare generated responses with predefined keywords.
10. Calculate the keyword coverage percentage.
11. Store individual evaluation results in a CSV file.
12. Calculate the average score for each prompting technique.
13. Generate a performance comparison table.
14. Visualize the results using a bar graph.
15. Save the final results.

## Working Principle

```text
                  Start
                    |
                    v
          Load Gemini API Key
                    |
                    v
          Load Golden Dataset
                    |
                    v
       Select Prompting Technique
                    |
        ┌───────────┼───────────┐
        v           v           v
    Zero-Shot   Few-Shot    Role Prompt
        |           |           |
        └───────────┼───────────┘
                    v
         Generate Gemini Response
                    |
                    v
         Calculate Keyword Score
                    |
                    v
           Store Evaluation Data
                    |
                    v
         Compare Average Scores
                    |
                    v
          Generate CSV and Graph
                    |
                    v
                   End
```

## Evaluation Metric

### Keyword Coverage Score

The generated response is evaluated by checking the presence of predefined keywords from the golden dataset.

The comparison is case-insensitive.

$$
Keyword\ Score = \frac{Matched\ Keywords}{Total\ Keywords} \times 100
$$

### Example Calculation

Expected keywords:

```text
["splitting", "text", "tokens"]
```

Generated answer:

```text
Tokenization converts text into smaller tokens.
```

Matched keywords:

```text
["text", "tokens"]
```

Therefore,

$$
Keyword\ Score = \frac{2}{3} \times 100
$$

$$
Keyword\ Score = 66.67\%
$$

### Average Keyword Score

$$
Average\ Score = \frac{Sum\ of\ Keyword\ Scores}{Total\ Questions}
$$

### Full Keyword Match

A response is considered a full keyword match when all the expected keywords are present in the generated answer.

## Experimental Configuration

| Parameter | Value |
|-----------|-------|
| Model | Gemini 3.5 Flash Lite |
| Temperature | 0 |
| Dataset Size | 30 Questions |
| Prompting Techniques | 3 |
| Total Responses Evaluated | 90 |
| Response Length Instruction | 1–3 Sentences |
| Evaluation Method | Keyword Coverage |
| Visualization | Bar Graph |

## Experimental Results

The following results were obtained after successfully evaluating all 90 responses.

| Prompting Technique | Total Questions | Full Keyword Matches | Average Keyword Score |
|---------------------|-----------------|----------------------|-----------------------|
| Zero-Shot | 30 | 7 | 63.89% |
| Few-Shot | 30 | 6 | 64.72% |
| Role Prompting | 30 | 8 | **67.78%** |

## Graphical Representation

### Gemini Prompting Techniques Comparison

![Gemini Prompting Techniques Comparison](prompt_comparison.png)

## Performance Ranking

| Rank | Prompting Technique | Average Score |
|------|---------------------|---------------|
| 1 | Role Prompting | 67.78% |
| 2 | Few-Shot Prompting | 64.72% |
| 3 | Zero-Shot Prompting | 63.89% |

## Output Files

The following files were automatically generated after successful execution.

- [Detailed Evaluation Results](prompt_evaluation_results.csv)
- [Performance Comparison Summary](prompt_comparison_summary.csv)
- [Performance Comparison Graph](prompt_comparison.png)
- [Golden Dataset](golden_set.json)

## Error Handling and Recovery

The implementation includes mechanisms to handle API limitations and preserve evaluation progress.

- Automatic retry for API rate limit errors.
- Time delays between API requests.
- Automatic saving of completed responses.
- Resumption of previously interrupted evaluations.
- Skipping already evaluated questions.
- Validation of API key availability.
- Handling empty API responses.

## Observations

- Role Prompting achieved the highest average keyword score of 67.78%.
- Few-Shot Prompting achieved an average keyword score of 64.72%.
- Zero-Shot Prompting achieved an average keyword score of 63.89%.
- Role Prompting achieved 8 full keyword matches.
- Zero-Shot Prompting achieved 7 full keyword matches.
- Few-Shot Prompting achieved 6 full keyword matches.
- Role Prompting outperformed Zero-Shot Prompting by 3.89 percentage points.
- Role Prompting outperformed Few-Shot Prompting by 3.06 percentage points.
- All 90 responses were successfully evaluated.

## Advantages

- Automated evaluation of multiple prompting techniques.
- Reusable golden dataset.
- Quantitative performance comparison.
- Automatic generation of CSV reports.
- Graphical visualization of results.
- Recovery from interrupted evaluations.
- Secure API key management through environment variables.

## Limitations

- Keyword matching cannot fully evaluate semantic correctness.
- Correct answers containing synonyms may receive lower scores.
- Incorrect answers containing expected keywords may receive higher scores.
- API rate limits can increase execution time.
- Performance may vary depending on the model and dataset.
- The experiment uses a limited dataset of 30 questions.

## Applications

- Prompt engineering and optimization
- Large Language Model evaluation
- Educational chatbots
- Automated question-answering systems
- Generative AI research
- AI-based tutoring systems
- Prompt selection and performance analysis

## Learning Outcomes

- Understood Zero-Shot, Few-Shot and Role Prompting techniques.
- Learned how to integrate the Gemini API with Python.
- Implemented automated evaluation using a golden dataset.
- Calculated keyword coverage and average performance scores.
- Generated CSV reports using Pandas.
- Visualized experimental results using Matplotlib.
- Learned how to handle API rate limits and interrupted executions.
- Understood the importance of prompt design in Generative AI applications.

## Result

The experiment successfully implemented and compared Zero-Shot, Few-Shot and Role Prompting techniques using the Gemini API and a golden dataset containing 30 questions.

A total of 90 responses were generated and evaluated. Role Prompting achieved the highest average keyword coverage of 67.78%, followed by Few-Shot Prompting at 64.72% and Zero-Shot Prompting at 63.89%.

## Conclusion

The experiment demonstrated that different prompting techniques can influence the responses generated by Large Language Models.

Role Prompting achieved the highest average keyword coverage in this experiment. Providing a specific expert role helped the model include more of the expected terminology on the selected dataset.

The experiment also demonstrated the importance of structured prompt design, automated evaluation and performance visualization. Additional semantic and human evaluation would be required to establish overall answer accuracy.

## References

- [Google Gemini API Documentation](https://ai.google.dev/gemini-api/docs)
- [Google AI Studio](https://aistudio.google.com/)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)
- [Python Documentation](https://docs.python.org/3/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/)

---

## Author

**Name:** Meghana  
**Registration Number:** 2520030245  
**Subject:** Generative AI  
**Experiment:** 20  
**GitHub:** [meghana0707](https://github.com/meghana0707)
