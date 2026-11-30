# Day 3 – Building Your First AI Agent with LangChain

An introductory project exploring AI agent fundamentals by building a rule-bound customer support assistant for **Sweet Crumbs Home Bakery** using LangChain and the Groq API.

## 📋 Project Overview

Unlike a standard chatbot that simply responds to prompts, an **AI Agent** can reason, follow instructions, maintain conversation state, and execute actions using external tools.

In this project, I built a bilingual (English and Telugu) bakery customer support assistant that follows predefined business rules, maintains conversation history, evaluates responses using automated tests, and introduces the LangChain agent architecture.

## 🎯 Learning Objectives

- Understand the difference between a stateless chatbot and an AI agent.
- Learn the four core components of an AI agent:
  - Model
  - Instructions
  - Tools
  - Loop
- Build a LangChain LCEL pipeline using `prompt | llm | parser`.
- Integrate the Groq API with LangChain.
- Implement multi-turn conversation memory.
- Create an automated evaluation system using `tests.csv`.
- Initialize an agent using LangChain's `create_agent`.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Programming Language |
| LangChain | AI Application Framework |
| LangChain Core | Prompt Templates and Output Parsing |
| LangChain Groq | Groq API Integration |
| Groq API | LLM Inference |
| GPT-OSS-20B | Language Model |
| Google Colab | Development Environment |

## 🧁 Business Scenario – Sweet Crumbs Home Bakery

The AI assistant acts as a customer support representative for a home bakery.

### 1. Bakery Menu

| Product | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

### 2. Business Rules

The assistant must follow these predefined rules:

1. **Order Notice:** All orders require at least 24 hours' advance notice.
2. **Eggless Options:** Eggless versions are available for every cake.
3. **Delivery:** Never promise specific delivery times or locations.
4. **Unknown Information:** Respond strictly with "I'll check with the owner."
5. **Price Calculation:** Calculate order totals accurately.
6. **Response Length:** Keep every response friendly and under 50 words.
7. **Language Support:** Respond in English or Telugu, matching the customer's input language.

## 🚀 Implementation Steps

### Step 1 – Install Dependencies

Install the required LangChain packages in Google Colab.

```bash
pip install langchain langchain-groq
```

### Step 2 – Configure Groq API Key

Store the Groq API key in Google Colab Secrets using the name `GROQ_API_KEY`.

Load the key into the environment:

```python
import os
from google.colab import userdata

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")
```

### Step 3 – Initialize the Language Model

Initialize the Groq chat model with a temperature of 0.3 to encourage consistent responses.

```python
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)
```

### Step 4 – Define System Instructions and Prompt Template

Define the bakery menu and business rules inside the system prompt.

Use `ChatPromptTemplate` and `MessagesPlaceholder` to support conversation history.

```python
import json
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

SYSTEM = f"""ROLE:
You are the friendly assistant for Sweet Crumbs Home Bakery.

FACTS:
Menu with prices in rupees: {json.dumps(MENU)}
Orders need 24 hours' notice.
All cakes have eggless versions.

RULES:
Never promise delivery time or place.
If information is not available, say: "I'll check with the owner."
Work out totals carefully.
Keep responses under 50 words.
Be friendly.
Respond in English or Telugu, matching the customer's language."""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()
```

### Step 5 – Implement Conversation Memory

Maintain conversation history using a Python list.

This allows the assistant to remember previous messages and respond to follow-up questions.

```python
history = []

def ask(question: str) -> str:
    answer = chain.invoke({
        "history": history,
        "question": question
    })

    history.append({"role": "human", "content": question})
    history.append({"role": "ai", "content": answer})

    return answer

# Usage
print(ask("Hi, I'm Ravi. Do you make eggless cakes?"))
print(ask("What's my name?"))
```

### Step 6 – Automated Testing Using tests.csv

Create a CSV file named `tests.csv` to evaluate whether the assistant follows the predefined instructions.

**Sample tests.csv:**

```csv
question,must_include
"Do you make eggless cakes?","eggless"
"Can I order a cake today?","24 hours"
```

**Evaluation Runner:**

```python
import csv

def run_tests(path="tests.csv"):
    passed, total = 0, 0

    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            total += 1

            answer = chain.invoke({
                "history": [],
                "question": row["question"]
            })

            if row["must_include"].lower() in answer.lower():
                passed += 1
                print(f"PASS: {row['question']}")
            else:
                print(f"FAIL: {row['question']} -> Got: {answer}")

    if total > 0:
        print(f"\nScore: {passed}/{total} ({passed / total * 100:.2f}%)")

run_tests()
```

The evaluation script checks whether the generated response contains the expected keyword and calculates the overall pass percentage.

### Step 7 – Initialize the LangChain Agent

Initialize the agent architecture using LangChain's `create_agent`.

In this stage, the agent is initialized without external tools. Tool integration will be explored in Day 4.

```python
from langchain.agents import create_agent

agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=SYSTEM
)

result = agent.invoke({
    "messages": [
        {"role": "user", "content": "Do you make eggless cakes?"}
    ]
})

print(result["messages"][-1].content)
```

## 🧪 Verification Scenarios

The assistant can be tested using the following customer queries.

| Customer Query | Expected Behavior |
|---|---|
| Do you have eggless cakes? | Confirm eggless availability |
| Can I order a cake today? | Explain the 24-hour notice requirement |
| Do you deliver to my town? | Avoid promising delivery details |
| What is the price of six cupcakes? | Calculate ₹480 |
| What is the price of a chocolate cake? | Return ₹650 |

## 📚 Practice Tasks

### 1. Domain Adaptation
Rewrite the `SYSTEM` prompt to create an assistant for a different local business.

### 2. Expand Test Coverage
Add 10 different customer queries to `tests.csv`, including:
- English queries
- Telugu queries
- Pricing questions
- Order-related questions
- Out-of-scope questions

### 3. Prompt A/B Testing
Modify one rule in the system prompt and compare the evaluation pass percentage before and after the modification.

### 4. Temperature Experiment
Increase the temperature from `0.3` to `1.0` and run the same prompts multiple times to observe response variations.

### 5. Architecture Classification
Categorize three real-world business tasks into the following categories:

- Plain Code
- Single LLM Call
- Autonomous Agent

## 📌 Key Takeaways

Through this project, I explored the fundamentals of building AI agents with LangChain and Groq.

- Understood how AI agents differ from traditional chatbots.
- Learned to construct LCEL-based LLM pipelines.
- Implemented conversation memory for multi-turn interactions.
- Developed a CSV-based automated response evaluation system.
- Initialized an agent architecture using `create_agent`.
- Explored prompt engineering and temperature-based response variations.
