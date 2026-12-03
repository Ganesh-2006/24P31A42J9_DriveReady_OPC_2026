# Day 05 – Memory and Retrieval-Augmented Generation (RAG) | Sweet Crumbs AI

> **Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
> **Department of Technical Training (DoTT), Aditya University**

## 📌 Project Overview

**Sweet Crumbs AI** is an AI-powered bakery assistant designed to help customers get information about bakery products, ordering policies, delivery, payments, and other business-related queries.

On Day 5, I explored how AI agents can maintain conversation memory and retrieve relevant information from external knowledge sources using Retrieval-Augmented Generation (RAG).

The implementation uses LangGraph's `InMemorySaver` for conversation memory and ChromaDB for storing and retrieving bakery FAQs through semantic search.

By combining memory and knowledge retrieval, the assistant can maintain separate customer conversations and provide answers based on the bakery's predefined business policies.

## 🎯 Objectives

- Understand different types of memory used in AI agents.
- Implement conversation memory using LangGraph.
- Understand the role of thread IDs in maintaining separate conversations.
- Explore embeddings and semantic similarity.
- Understand vector databases and ChromaDB.
- Store and retrieve business information using ChromaDB.
- Learn the fundamentals of Retrieval-Augmented Generation (RAG).
- Build a custom `search_faq()` tool for retrieving bakery information.
- Develop a bakery assistant with memory and knowledge retrieval capabilities.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Colab | Development environment |
| LangChain | AI agent and tool integration |
| LangGraph | Conversation memory management |
| Groq API | Language model access |
| GPT-OSS-120B | Language model |
| ChromaDB | Vector database and knowledge storage |
| Embeddings | Semantic representation of text |

## 🧠 Key Concepts Implemented

### 1. Understanding Three Types of Memory

Explored three important types of memory used in AI agents:

**1. Conversation Memory**

Maintains previous messages exchanged between the customer and the AI assistant.

**2. Customer Memory**

Helps maintain customer-related information and preferences across interactions.

**3. Knowledge**

Provides access to external business information, such as bakery policies, product details, and frequently asked questions.

**Key Learning:** Different types of memory help AI agents maintain context and access relevant information during customer interactions.

### 2. Implementing Conversation Memory

Implemented conversation memory using LangGraph's `InMemorySaver` checkpointer.

Used thread IDs to maintain separate conversation histories for different customers.

**Important Components:**

- `InMemorySaver()` – Maintains conversation state.
- `thread_id` – Identifies individual conversations.
- `agent.invoke()` – Executes the AI agent with the supplied conversation configuration.
- `configurable` – Passes the thread ID to the agent.

**Key Learnings:**

- Conversation history can be maintained between multiple interactions.
- The same thread ID continues an existing conversation.
- Different thread IDs maintain separate conversation states.
- The agent can use previous messages to understand customer context.

### 3. Understanding Embeddings and Semantic Search

Explored how text can be represented as numerical vectors called embeddings.

Embeddings help identify similarities between text based on meaning rather than only matching exact words.

For example:

- "Do you deliver to my location?"
- "Can I get my order delivered?"

Although these questions use different words, they express a similar meaning.

**Key Learning:** Semantic search helps AI systems retrieve relevant information even when customer questions do not exactly match the stored FAQ text.

### 4. Introduction to Vector Databases Using ChromaDB

Used ChromaDB to store bakery FAQs and retrieve relevant information through semantic search.

Created a ChromaDB collection named:

**`sweet_crumbs_faq`**

Stored the following bakery information:

- Delivery policies
- Payment methods
- Cancellation policies
- Photo cake requirements
- Regular order notice
- Eggless cake availability
- Allergen information
- Cake storage instructions
- Cake message availability
- Candle availability
- Bulk-order discounts
- Bakery pickup timings

**Important Operations:**

- `chromadb.Client()` – Creates a ChromaDB client.
- `get_or_create_collection()` – Creates or accesses a collection.
- `faq.upsert()` – Stores or updates FAQ documents.
- `faq.count()` – Returns the number of stored records.
- `faq.query()` – Searches for relevant information.

**Key Learning:** A vector database helps organize business knowledge and retrieve relevant documents based on the meaning of customer queries.

### 5. Understanding Retrieval-Augmented Generation (RAG)

Explored Retrieval-Augmented Generation, which allows an AI assistant to use external information while generating responses.

RAG consists of three main stages:

**1. Retrieval**

Searches the knowledge base for information relevant to the customer's question.

**2. Augmentation**

Provides the retrieved information as additional context for generating an answer.

**3. Generation**

Uses the language model to prepare a natural-language response based on the retrieved information.

**Key Learning:** RAG helps AI agents answer business-related questions using external knowledge instead of relying entirely on information learned during model training.

### 6. Building a Custom FAQ Search Tool

Created a custom `search_faq()` function using LangChain's `@tool` decorator.

The tool searches the ChromaDB knowledge base and retrieves the three most relevant FAQ documents.

**Implementation:**

- Accepts a customer question as input.
- Performs semantic search using `faq.query()`.
- Retrieves the top three matching documents.
- Returns the retrieved information to the AI agent.

**Key Learning:** Custom search tools allow AI agents to access external knowledge sources and provide more relevant responses to customer queries.

### 7. Creating the Sweet Crumbs AI Agent with Memory and RAG

Created an AI agent using LangChain's `create_agent()` function.

Integrated the following tools:

- `get_price`
- `is_open`
- `log_order`
- `search_faq`

Used the Groq API with the **GPT-OSS-120B** model.

Implemented conversation memory using `InMemorySaver()`.

**Agent Responsibilities:**

- Answer customer questions about bakery policies.
- Retrieve relevant information from ChromaDB.
- Provide delivery and payment information.
- Explain cancellation and pickup policies.
- Remember previous conversation context.
- Maintain separate conversations using thread IDs.
- Assist customers with bakery ordering requirements.

**Important Rule:** For bakery policy questions, the agent must use `search_faq()` and answer only using the retrieved information. If the required information is unavailable, it responds that it will check with the owner.

## ⚙️ Implementation Workflow

```text
             Customer Query
                   |
                   v
              Sweet Crumbs AI
                   |
                   v
              LangChain Agent
                   |
          +--------+--------+
          |                 |
          v                 v
    Conversation          Knowledge
       Memory              Retrieval
          |                 |
          v                 v
    InMemorySaver         ChromaDB
          |                 |
          v                 v
      Thread ID          search_faq()
          |                 |
          +--------+--------+
                   |
                   v
             Groq LLM
                   |
                   v
          Generate Response
                   |
                   v
            Customer Reply
```

## 🧪 Sample Queries

The following queries can be used to test Sweet Crumbs AI:

1. Do you deliver to my location?
2. Does the plum cake contain nuts?
3. What payment methods do you accept?
4. Can I cancel my order before pickup?
5. Do you provide eggless cakes?
6. How much advance payment is required?
7. How much notice is required for regular orders?
8. Can I order a customized photo cake?
9. What are your bakery pickup timings?
10. What's my name, and will I pay for delivery?

## 📚 Key Learnings

- Understood the three types of memory used in AI agents.
- Implemented conversation memory using LangGraph's `InMemorySaver`.
- Learned how thread IDs maintain separate customer conversations.
- Explored embeddings and semantic similarity.
- Understood vector databases and ChromaDB.
- Stored bakery FAQs using ChromaDB collections.
- Implemented semantic search for retrieving relevant information.
- Learned the Retrieval, Augmentation, and Generation stages of RAG.
- Developed a custom `search_faq()` tool using LangChain.
- Integrated memory and knowledge retrieval into an AI agent.

## 🚀 Future Enhancements

- Implement persistent conversation memory.
- Store customer profiles and preferences.
- Expand the bakery knowledge base with additional FAQs.
- Support PDF and document-based knowledge retrieval.
- Improve semantic search accuracy.
- Add advanced order tracking capabilities.
- Integrate a permanent database for customer information.
- Develop a user-friendly bakery management dashboard.
- Implement multilingual customer support.
- Improve the RAG pipeline with advanced retrieval techniques.

## 👨‍💻 Project Information

| Detail | Information |
|---|---|
| Project Name | Sweet Crumbs AI – Smart Bakery Assistant |
| Program | Drive Ready – AI Agents \| One Person Company (OPC) Initiative |
| Department | Department of Technical Training (DoTT) |
| Institution | Aditya University |
| Day | 05 |
| Topic | Memory and Retrieval-Augmented Generation (RAG) |

## ✅ Conclusion

Day 5 provided practical experience in implementing conversation memory and Retrieval-Augmented Generation in AI agents.

Through **Sweet Crumbs AI – Smart Bakery Assistant**, I explored how LangGraph maintains separate customer conversations using thread IDs and how ChromaDB retrieves relevant bakery information through semantic search.

By combining conversation memory, vector databases, and RAG-based knowledge retrieval, I developed a better understanding of how AI agents can provide context-aware and knowledge-based responses for real-world business applications.
