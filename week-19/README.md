# Week 19 – Prompt Versioning Using a Prompt Registry

## Aim

To implement a prompt versioning system using Python that stores, manages and retrieves different versions of system and user prompts through a centralized prompt registry.

## Objectives

- Understand the concept of prompt engineering.
- Implement prompt versioning using Python.
- Store multiple versions of system and user prompts.
- Dynamically retrieve prompts based on user selection.
- Implement reusable prompt templates.
- Understand the importance of prompt management in Generative AI applications.

## Technologies Used

- Python 3
- Pathlib
- Visual Studio Code
- Git and GitHub

## Theory

### 1. Prompt Engineering

Prompt engineering is the process of designing and refining instructions given to Large Language Models (LLMs) to obtain relevant and accurate responses.

### 2. Prompt Versioning

Prompt versioning is a technique used to maintain multiple versions of prompts for testing, comparison and improvement.

It helps developers track changes, reuse existing prompts and compare different instructions.

### 3. Prompt Registry

A prompt registry is a centralized storage system used to organize, manage and retrieve different versions of prompts.

It provides:

- Centralized prompt management
- Prompt reusability
- Version selection
- Easier maintenance
- Consistency across applications

### 4. System Prompt

A system prompt defines the role, behavior and instructions of an AI model.

### 5. User Prompt

A user prompt contains the actual question or request provided by the user.

### 6. Prompt Template

A prompt template contains placeholders that can be dynamically replaced with user-provided values.

Example:

```text
Explain {topic} for a beginner with a practical example.
```

When the topic is Machine Learning, the resulting prompt becomes:

```text
Explain Machine Learning for a beginner with a practical example.
```

## Project Structure

```text
week-19/
│
├── prompt_registry/
│   │
│   ├── system/
│   │   ├── v1.txt
│   │   └── v2.txt
│   │
│   └── user/
│       ├── v1.txt
│       └── v2.txt
│
├── main.py
├── requirements.txt
└── README.md
```

## File Description

| File | Description |
|------|-------------|
| main.py | Main Python program for prompt versioning |
| requirements.txt | Information about project dependencies |
| system/v1.txt | Basic system prompt |
| system/v2.txt | Advanced system prompt |
| user/v1.txt | Basic user prompt template |
| user/v2.txt | Beginner-friendly user prompt template |
| README.md | Project documentation |

## Prompt Versions

### System Prompt – Version 1

```text
You are a Python programming teacher.
Explain concepts in simple language.
```

### System Prompt – Version 2

```text
You are an expert Python programming teacher.
Provide a definition, real-world example,
Python code, output and interview questions.
```

### User Prompt – Version 1

```text
Explain {topic}.
```

### User Prompt – Version 2

```text
Explain {topic} for a beginner
with a practical example.
```

## Requirements

- Python 3
- Visual Studio Code

The pathlib module is included in the Python Standard Library.

No external libraries, API keys or AI model downloads are required.

## Installation and Execution

### Step 1: Navigate to the Project Directory

```bash
cd week-19
```

### Step 2: Run the Python Program

```bash
python main.py
```

### Step 3: Provide User Inputs

```text
Enter topic: Machine Learning
Enter system version (v1/v2): v1
Enter user version (v1/v2): v2
```

## Algorithm

1. Import the Path class from the pathlib module.
2. Create a directory named prompt_registry.
3. Create separate directories for system and user prompts.
4. Define multiple versions of system prompts.
5. Store system prompts in individual text files.
6. Define multiple versions of user prompt templates.
7. Store user prompts in individual text files.
8. Define a function to load the selected prompt version.
9. Accept the topic and prompt versions from the user.
10. Retrieve the selected system and user prompts.
11. Replace the topic placeholder with the user-provided topic.
12. Display the final prompts and selected versions.

## Working Principle

```text
             Start
               |
               v
      Create Prompt Registry
               |
               v
       Store Prompt Versions
               |
               v
        Accept User Inputs
               |
               v
      Load Selected Prompts
               |
               v
       Replace Placeholder
               |
               v
       Display Final Prompts
               |
               v
              End
```

## Sample Input

| Parameter | Value |
|-----------|-------|
| Topic | Machine Learning |
| System Version | v1 |
| User Version | v2 |

## Sample Output

```text
Enter topic: Machine Learning
Enter system version (v1/v2): v1
Enter user version (v1/v2): v2

SYSTEM PROMPT:

You are a Python programming teacher.
Explain concepts in simple language.

USER PROMPT:

Explain Machine Learning for a beginner
with a practical example.

Selected system version: v1
Selected user version: v2
```

## Prompt Version Combinations

| Combination | System Version | User Version | Description |
|-------------|----------------|--------------|-------------|
| 1 | v1 | v1 | Simple teaching instructions and basic explanation |
| 2 | v1 | v2 | Simple teaching instructions with a practical example |
| 3 | v2 | v1 | Detailed teaching instructions and basic request |
| 4 | v2 | v2 | Detailed teaching instructions with a beginner-friendly request |

## Key Python Functions Used

| Function | Purpose |
|----------|---------|
| Path() | Creates filesystem path objects |
| mkdir() | Creates directories |
| write_text() | Writes prompts into text files |
| read_text() | Reads stored prompt files |
| input() | Accepts user input |
| format() | Replaces placeholders dynamically |
| print() | Displays the final output |

## Observations

- The prompt registry was created automatically during execution.
- Separate directories were generated for system and user prompts.
- Two versions of each prompt were stored successfully.
- The selected prompt versions were retrieved correctly.
- The topic placeholder was dynamically replaced with Machine Learning.
- Different combinations of system and user prompts can be selected independently.

## Advantages

- Improves prompt organization.
- Supports reusable prompt templates.
- Simplifies prompt selection and comparison.
- Reduces duplication of prompt definitions.
- Supports experimentation with different instructions.
- Provides a foundation for managing prompts in LLM applications.

## Limitations

- The current implementation overwrites prompt files during each execution.
- Only predefined prompt versions are supported.
- The program displays the selected prompts without sending them to an LLM.
- Invalid version inputs are not handled automatically.

## Applications

- Generative AI applications
- AI chatbots
- Educational assistants
- Prompt engineering platforms
- LLM testing and evaluation
- Automated content generation systems

## Learning Outcomes

- Understood the concept of prompt versioning.
- Learned how to create and manage a prompt registry.
- Implemented file and directory management using pathlib.
- Understood the difference between system and user prompts.
- Implemented dynamic prompt formatting.
- Learned how to retrieve different prompt versions based on user input.

## Result

The prompt versioning system was successfully implemented using Python. The program created a prompt registry, stored multiple versions of system and user prompts, retrieved the selected versions and dynamically formatted the user prompt using the provided topic.

## Conclusion

This experiment demonstrated the importance of prompt versioning and centralized prompt management in Generative AI applications. The implementation enables users to organize, retrieve and reuse different prompt templates efficiently.

The experiment also demonstrated how Python file-handling operations can be used to build a simple prompt registry for future integration with Large Language Models.

## References

- [Python Documentation](https://docs.python.org/3/)
- [Python Pathlib Documentation](https://docs.python.org/3/library/pathlib.html)
- [Python String Formatting](https://docs.python.org/3/library/string.html)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)

---

## Author

**Name:** Meghana  
**Registration Number:** 2520030245  
**Subject:** Generative AI  
**Experiment:** 19  
**GitHub:** [meghana0707](https://github.com/meghana0707)
