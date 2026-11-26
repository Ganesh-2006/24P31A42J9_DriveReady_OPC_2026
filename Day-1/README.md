# Day 1 – How LLMs Work and Your First API Call

## Project: CampusConnect – College Enquiry Assistant

### Overview
CampusConnect is a simple AI-powered college enquiry assistant built using Python and a Large Language Model (LLM). It answers students' questions about college courses, admissions, and scholarships based on predefined instructions.

### Technologies Used
- Python
- LangChain
- Groq API
- LLM: `openai/gpt-oss-120b`

### Features
- Answers questions about B.Tech, MBA, and MCA courses.
- Provides basic admission-related information.
- Answers scholarship-related queries.
- Follows predefined system instructions.
- Responds politely in under 60 words.
- Avoids guaranteeing admissions or scholarships.
- Admits when it does not know an answer.

### System Prompt
The assistant follows these instructions:

```python
SYSTEM = """You are the assistant for CampusConnect College.
Facts: we offer B.Tech, MBA, and MCA courses; admissions depend on eligibility criteria; scholarship details depend on student eligibility.
Rules: never guarantee admission or scholarships; if you do not know, say so.
Format: reply politely in under 60 words."""
```

### Implementation
1. Installed and imported the LangChain Groq package.
2. Configured the Groq API key using Google Colab Secrets.
3. Initialized the LLM using `ChatGroq`.
4. Created an `ask()` function to send questions to the model.
5. Tested the assistant with different college-related questions.
6. Explored a separate Prompt Guard API call.

### Sample Questions
```python
print(ask("What courses does your college offer?"))
print(ask("Can I get admission into B.Tech?"))
print(ask("Do you provide scholarships?"))
print(ask("Can you guarantee me an MBA seat?"))
```

### Learning Outcomes
- Understood how to create a system prompt.
- Learned how to connect Python applications with an LLM API.
- Explored LangChain and Groq.
- Learned how system instructions influence AI responses.
- Explored a basic Prompt Guard example.

### How to Run
1. Open the notebook in Google Colab.
2. Add your `GROQ_API_KEY` under Colab Secrets.
3. Run the notebook cells in order.
4. Use the `ask()` function to interact with the assistant.

---

**Program:** DriveReady 8.0 – AI Agents / One Person Company (OPC)  
**Day:** 1  
**Project:** CampusConnect – College Enquiry Assistant
