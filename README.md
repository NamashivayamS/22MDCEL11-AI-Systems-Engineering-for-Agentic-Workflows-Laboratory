# 22MDCEL11 - AI Systems Engineering for Agentic Workflows Laboratory

## [Exercise 1](EX-1) - Creating agentic workflows from scratch

### Aim

To implement three agentic workflows using Python and Ollama and understand how the order of the prompts changes the way a task is done.

I used the same model (`llama3.2:3b`) for all three programs. In each program, the `ask_ollama()` function uses Python's `requests` library to send a prompt to Ollama at `http://localhost:11434/api/generate` and returns the answer.

### Working

#### 1. [Prompt chaining](EX-1/prompt_chaining.py)

I used prompt chaining to write a short article. Each step uses the output of the previous step.

For example, if I enter `Rainwater harvesting`, the program works like this.

1. It asks the model to prepare an outline. The outline might cover how rainwater is collected, stored and used.
2. It sends this outline back to the model to write the article.
3. It sends the article back for grammar corrections and simpler wording.

The program prints all three stages so I can compare the first draft with the improved article.

#### 2. [Routing](EX-1/routing.py)

I used routing to choose how to answer a question. First, the model classifies the question. Then an `if-elif-else` statement selects the next prompt.

| Sample question | Expected category | What the program asks the model to do |
| --- | --- | --- |
| What is 15% of 200? | MATH | Solve it step by step |
| How do I reverse a list in Python? | CODING | Give the code and explain it |
| Why is the sky blue? | GENERAL | Give a clear explanation |

The program runs only one of these three branches and prints the category and the answer.

#### 3. [Parallelization](EX-1/parallelization.py)

I used `ThreadPoolExecutor` to send the same text to three tasks. One summarizes it, one checks the sentiment and one finds the keywords. Since none of them needs another task's answer, the program submits all three before waiting for the results.

Here is a sample run. The exact wording can vary.

```text
Enter text: I enjoyed the Python lab because the examples were easy to follow.

Summary: The student enjoyed the Python lab.
Sentiment: Positive, because the student liked the examples.
Keywords: Python, lab, examples
```

### How to run

Install Python and Ollama, then start the Ollama app. Open a terminal in the main repository folder and run these commands once.

```powershell
python -m pip install requests
ollama pull llama3.2:3b
```

Run any one of the following commands and enter the input when prompted.

```powershell
python EX-1/prompt_chaining.py
python EX-1/routing.py
python EX-1/parallelization.py
```
