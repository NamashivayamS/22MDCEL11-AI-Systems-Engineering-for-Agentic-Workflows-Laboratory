22MDCEL11 - AI Systems Engineering for Agentic Workflows Laboratory

Exercise 1 - Creating agentic workflows from scratch

Aim

To implement prompt chaining, routing and parallelization using Python and Ollama.

Working

I used the llama3.2:3b model for all three programs. The ask_ollama() function sends a prompt to Ollama and returns the answer.

Prompt chaining

I enter a topic like rainwater harvesting. The program first gets an outline from the model. It uses the outline to write a short article. It then sends the article back to the model to correct the grammar and make it easier to read. The program displays all three outputs.

Routing

I enter a question and the model classifies it as MATH, CODING or GENERAL. The program uses an if-elif-else statement to choose the next prompt. For example, if I ask what 15% of 200 is, the expected category is MATH. The program then asks the model to solve it step by step. For coding questions it asks for code with an explanation. For other questions it asks for a simple answer.

Parallelization

I enter a sentence and the program uses ThreadPoolExecutor to start three tasks on the same text. One gives a summary, another checks the sentiment and the third finds the keywords. Each task can start without waiting for the others to finish.

For example, if I enter "I enjoyed the Python lab", the sentiment should be positive and the keywords could be Python and lab.

How to run

Install Python and Ollama. Open the Ollama app and run these commands once from the main project folder.

python -m pip install requests
ollama pull llama3.2:3b

Run any one of these programs.

python EX-1/prompt_chaining.py
python EX-1/routing.py
python EX-1/parallelization.py
