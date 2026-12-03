# Day 06 – Workflows and LangGraph | Sweet Crumbs AI

> **Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
> **Department of Technical Training (DoTT), Aditya University**

## 📌 Project Overview

**Sweet Crumbs AI** is an AI-powered bakery assistant designed to handle customer enquiries and cake ordering requests through specialized AI agents.

On Day 6, I explored how to build structured AI workflows using LangGraph and route customer messages to different specialized agents based on their intent.

The implementation uses LangChain, LangGraph, Groq LLM, and Pydantic to classify customer messages and direct them to the appropriate agent.

Instead of handling every request through a single agent, the workflow uses separate FAQ and Order agents to manage different bakery operations.

## 🎯 Objectives

- Understand the difference between workflows and AI agents.
- Explore different AI planning techniques.
- Implement customer intent classification using Python and Pydantic.
- Define shared workflow state using `TypedDict`.
- Understand nodes and edges in LangGraph.
- Build workflows using `StateGraph`.
- Implement conditional routing using `add_conditional_edges()`.
- Create specialized FAQ and Order agents.
- Execute and monitor workflows using LangGraph.
- Understand how multiple agents can work together within a structured workflow.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Colab | Development environment |
| LangChain | AI agent creation and tool integration |
| LangGraph | Workflow construction and execution |
| Groq API | Language model access |
| GPT-OSS-120B | Language model |
| Pydantic | Structured output and intent validation |
| TypedDict | Defining workflow state |

## 🧠 Key Concepts Implemented

### 1. Understanding Workflows vs Agents

Explored how workflows and AI agents differ in their execution and decision-making approaches.

**Workflows:**
- Follow a predefined execution structure.
- Use defined nodes and transitions.
- Control how tasks are processed.
- Support predictable task execution.

**AI Agents:**
- Make decisions based on customer requests.
- Select appropriate tools to perform tasks.
- Handle tasks requiring intelligent decision-making.
- Generate responses based on available information.

**Key Learning:** Workflows control the overall execution process, while AI agents handle individual tasks that require flexible decision-making.

### 2. Exploring AI Planning Techniques

Learned about different planning approaches used in AI systems.

**1. Chain-of-Thought**

A reasoning approach where an AI model works through intermediate steps before producing a final answer.

**2. ReAct (Reasoning and Acting)**

Combines reasoning with actions such as calling tools to complete a task.

**3. Plan-and-Execute**

Separates task planning from execution by first creating a plan and then carrying out its steps.

**Key Learning:** Different planning techniques help AI systems approach complex tasks in a more organized manner.

### 3. Implementing Customer Intent Classification

Created a structured intent classifier using Pydantic and the Groq language model.

Defined an `Intent` model with three possible categories:

| Intent | Description |
|---|---|
| order | Customer wants to purchase or book cakes |
| faq | Customer asks about prices, timings or bakery policies |
| other | Greetings or unrelated queries |

Used the following components:

- `Literal` – Restricts the output to predefined intent values.
- `BaseModel` – Defines the structured output model.
- `Field` – Provides descriptions for intent classification.
- `with_structured_output()` – Configures the LLM to return structured output.

Created a `classify()` function to identify customer intent and update the workflow state.

**Key Learning:** Structured output helps the workflow receive consistent classification results instead of relying on unrestricted text responses.

### 4. Defining LangGraph State Using TypedDict

Created a `BakeryState` class using `TypedDict` to define the information shared between workflow nodes.

The state contains three fields:

| Field | Purpose |
|---|---|
| message | Stores the customer's original message |
| intent | Stores the classified customer intent |
| reply | Stores the generated response |

**Key Learning:** Shared state allows different workflow nodes to access and update information throughout the execution process.

### 5. Understanding Nodes and Edges in LangGraph

Used LangGraph's `StateGraph` to create a structured workflow.

**Nodes Implemented:**

- `classify` – Identifies the customer's intent.
- `faq` – Handles bakery-related questions.
- `order` – Processes cake ordering requests.
- `other` – Handles greetings and unrelated queries.

**Important Components:**

- `StateGraph()` – Creates the workflow builder.
- `add_node()` – Registers individual workflow functions.
- `add_edge()` – Defines a fixed connection between nodes.
- `START` – Represents the beginning of the workflow.
- `END` – Represents the completion of the workflow.

**Key Learning:** Nodes perform individual tasks, while edges define how information moves between different stages of a workflow.

### 6. Implementing Conditional Routing

Implemented conditional routing to direct customer messages to the appropriate workflow node.

Created a `route()` function that returns the classified intent from the workflow state.

Used `add_conditional_edges()` to define the routing logic.

**Routing Structure:**

| Customer Intent | Destination Node |
|---|---|
| order | Order Agent |
| faq | FAQ Agent |
| other | Other Node |

**Key Learning:** Conditional edges allow LangGraph to select the next execution path dynamically based on the current workflow state.

### 7. Creating Specialized AI Agents

Created two separate AI agents using LangChain's `create_agent()` function.

**1. FAQ Agent**

Designed to handle customer questions related to bakery information.

Integrated tools:
- `search_faq`
- `get_price`
- `is_open`

**Responsibilities:**
- Answer questions about bakery policies.
- Retrieve relevant FAQ information.
- Provide product pricing.
- Check bakery timings.
- Avoid guessing unavailable information.

**2. Order Agent**

Designed to assist customers with cake ordering.

Integrated tools:
- `get_price`
- `log_order`

**Responsibilities:**
- Understand customer cake requirements.
- Retrieve cake prices.
- Collect customer name, item, quantity and pickup date.
- Ask for missing information.
- Save orders using the available tool.
- Confirm the saved order details to the customer.

**Key Learning:** Specialized agents make it easier to divide business operations into smaller tasks and manage them through a common workflow.

### 8. Building and Executing the LangGraph Workflow

Created the complete bakery workflow by connecting the classification node with the FAQ, Order, and Other nodes.

**Implementation Steps:**

1. Initialize the workflow using `StateGraph(BakeryState)`.
2. Register all four nodes using `add_node()`.
3. Connect `START` to the classification node.
4. Configure conditional routing using `add_conditional_edges()`.
5. Connect each destination node to `END`.
6. Compile the workflow using `compile()`.

**Execution Methods Explored:**

- `compile()` – Builds the executable workflow.
- `invoke()` – Executes a workflow and returns its result.
- `stream()` – Provides intermediate workflow updates.
- `draw_mermaid_png()` – Visualizes the graph structure.

**Practical Implementation:** Used `graph.stream()` with `stream_mode="updates"` to observe the execution updates for different customer messages.

## ⚙️ Implementation Workflow

```text
                Customer Message
                       |
                       v
                Intent Classifier
                 (Pydantic)
                       |
                       v
                 Classified Intent
                       |
              +--------+--------+
              |        |        |
              v        v        v
            Order     FAQ     Other
              |        |        |
              v        v        v
          Order     FAQ       General
          Agent    Agent      Response
              |        |        |
              +--------+--------+
                       |
                       v
                 Final Response
                       |
                       v
                    Customer
```

## 🧪 Sample Queries

The following queries can be used to test the Sweet Crumbs AI workflow:

1. Do you deliver to my area?
2. I'm Ravi, book 2 eggless plum cakes for 24 December.
3. Good morning!
4. Is the plum cake nut-free?
5. What is the price of chocolate cake?
6. What are your bakery opening timings?
7. I want to order cupcakes for a birthday party.
8. Can I place an order for tomorrow?
9. Do you provide customized cakes?
10. What payment methods do you accept?

## 📚 Key Learnings

- Understood the difference between workflows and autonomous AI agents.
- Explored Chain-of-Thought, ReAct, and Plan-and-Execute techniques.
- Implemented structured intent classification using Pydantic.
- Learned how to define shared workflow state using `TypedDict`.
- Understood nodes, edges, START and END in LangGraph.
- Built a workflow using `StateGraph`.
- Implemented conditional routing based on customer intent.
- Created separate FAQ and Order agents.
- Integrated existing tools from previous project implementations.
- Executed workflows using `compile()` and `stream()`.
- Understood how specialized agents can operate within a common workflow.

## 🚀 Future Enhancements

- Add more specialized agents for delivery and payment enquiries.
- Implement conversation memory across workflow executions.
- Improve intent classification accuracy.
- Introduce more advanced conditional routing.
- Add human approval for important customer operations.
- Implement parallel execution for independent tasks.
- Integrate additional business tools and external services.
- Develop a visual dashboard for monitoring workflow execution.
- Implement persistent customer conversation management.
- Expand the workflow to support multiple bakery operations.

## 👨‍💻 Project Information

| Detail | Information |
|---|---|
| Project Name | Sweet Crumbs AI – Smart Bakery Assistant |
| Program | Drive Ready – AI Agents \| One Person Company (OPC) Initiative |
| Department | Department of Technical Training (DoTT) |
| Institution | Aditya University |
| Day | 06 |
| Topic | Workflows and LangGraph |

## ✅ Conclusion

Day 6 provided practical experience in designing structured AI workflows using LangGraph and integrating specialized agents for different business operations.

Through **Sweet Crumbs AI – Smart Bakery Assistant**, I implemented customer intent classification, shared workflow state, conditional routing, and separate FAQ and Order agents.

This implementation helped me understand how workflows can coordinate multiple AI agents and create organized, modular solutions for real-world business applications.
