# Day 2 – Prompts, Memory & Python Concepts

## Overview

Day 2 focuses on understanding how to control LLM responses using prompts, maintain conversational memory, and learn essential Python concepts required for building AI agents.

The session combines prompt engineering, conversation management, JSON handling and Python programming concepts through a practical case study.

## Topics Covered

### 1. Messages and Roles
- Understanding System, User and Assistant roles.
- Structure of messages sent to an LLM.
- How message roles influence model responses.

### 2. System Prompts
- Defining the role of an AI assistant.
- Providing facts and context.
- Setting rules and response formats.
- Understanding the importance of clear instructions.

### 3. Few-Shot Prompting
- Providing examples to guide model responses.
- Using input-output examples.
- Maintaining consistent response formats.

### 4. JSON Output
- Asking LLMs to generate structured JSON responses.
- Extracting information into predefined fields.
- Using `json.loads()` and `json.dumps()`.
- Converting JSON strings into Python dictionaries.

### 5. Conversation Memory
- Maintaining conversation history using Python lists.
- Storing user and assistant messages.
- Sending previous messages to the model.
- Managing conversation history using `MAX_TURNS`.
- Understanding context trimming and token usage.

### 6. Python Dictionaries
- Storing data using key-value pairs.
- Accessing dictionary values.
- Understanding `KeyError`.
- Using `.get()` for safe dictionary access.

### 7. Functions and Type Hints
- Creating reusable Python functions.
- Understanding parameters and return values.
- Using type hints.
- Writing function docstrings.

### 8. Decorators
- Understanding Python decorators.
- Using `@decorator` syntax.
- Understanding function wrapping.
- Implementing logging using a custom decorator.

### 9. Exception Handling
- Understanding `try` and `except`.
- Handling API rate-limit errors.
- Handling API connection errors.
- Providing friendly fallback responses instead of crashing.

## Practical Implementation

### Project: Sweet Crumbs Home Bakery Chatbot

Built a conversational AI chatbot for a fictional home bakery using Python and the Groq API.

**Features:**
- Provides menu information and cake prices.
- Answers questions about eggless cake availability.
- Follows the 24-hour advance order requirement.
- Maintains conversation history.
- Supports English and Telugu responses.
- Uses a structured system prompt with role, facts, rules and format.
- Includes a decorated pricing function with logging.
- Handles API rate-limit and connection errors.
- Limits conversation history to the latest messages.

### Bakery Menu

| Item | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

### Python Concepts Implemented

- `json` – JSON serialization and deserialization.
- `functools` – Creating a custom decorator.
- `get_price()` – Calculating the total price of an order.
- `log_call()` – Logging function calls and results.
- `chat()` – Handling chatbot conversations.
- `history` – Maintaining conversation context.
- `try-except` – Handling API errors.

## Technologies Used

- Python
- Google Colab
- Groq API
- OpenAI Python SDK
- GPT-OSS-20B

## API Configuration

1. Created a Groq API key using Groq Console.
2. Stored the API key in Google Colab Secrets.
3. Configured notebook access using `GROQ_API_KEY`.
4. Initialized the OpenAI client with the Groq API endpoint.
5. Connected to the GPT-OSS-20B model.

**Security:** API credentials are stored in Colab Secrets and are not hardcoded into the notebook.

## How to Run

1. Open the Day 2 notebook in Google Colab.
2. Install the required OpenAI library.
3. Configure the Groq API key in Colab Secrets.
4. Initialize the API client.
5. Execute the Python code cells.
6. Run the bakery chatbot.
7. Interact with the chatbot using different customer queries.
8. Type `bye`, `exit` or `quit` to terminate the chatbot.

## Learning Outcome

Understood how system prompts, few-shot examples, structured JSON, conversation memory and Python programming concepts work together in building conversational AI applications.

Gained practical experience in connecting an LLM through an API and implementing a basic memory-enabled chatbot.

---

**Day 2 – Agentic AI Learning Journey**
