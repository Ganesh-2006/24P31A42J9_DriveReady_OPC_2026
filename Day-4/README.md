# Day 04 – AI Agent Tools, Structured Output & Google Sheets Integration | EventEase AI

> **Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
> **Department of Technical Training (DoTT), Aditya University**

## 📌 Project Overview

**EventEase AI** is an AI-powered Smart Event Management Assistant designed to help customers and event organizers manage event planning and booking requests efficiently.

On Day 4, I explored how AI agents can use custom Python tools, validate structured data using Pydantic, and interact with Google Sheets for storing customer booking information.

The assistant uses LangChain and the Groq API to understand customer queries, retrieve event service prices, check date availability, and save event booking details to Google Sheets.

## 🎯 Objectives

- Understand how AI agents interact with external tools.
- Create custom Python tools using LangChain's `@tool` decorator.
- Implement structured data validation using Pydantic.
- Connect Google Sheets with Python using `gspread`.
- Retrieve event service prices from a predefined service menu.
- Check event date availability using sample calendar data.
- Build an AI agent using LangChain's `create_agent()`.
- Maintain conversation history during agent interactions.
- Develop a basic event booking management workflow.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Colab | Development environment |
| LangChain | AI agent and tool integration |
| LangChain Groq | Language model integration |
| Groq API | LLM access |
| GPT-OSS-20B | Language model |
| Pydantic | Structured data validation |
| Google Sheets | Booking data storage |
| gspread | Google Sheets integration |

## 🧠 Key Concepts Implemented

### 1. Understanding AI Agent Tools

Explored how AI agents use external tools to perform specific tasks instead of generating responses using only their language model knowledge.

In EventEase AI, tools are used for:

- Retrieving event service prices.
- Checking event date availability.
- Saving customer booking information.
- Managing event planning requests.

**Key Learning:** AI agent tools allow Python functions to perform real operations based on customer queries.

### 2. Creating Custom Tools Using LangChain

Implemented custom Python functions using LangChain's `@tool` decorator.

The following tools were developed:

**1. `get_price()`**

Retrieves the price of an event service from the predefined MENU dictionary and calculates the estimated total based on the requested quantity.

Available services include:
- Birthday decoration – ₹5,000
- Birthday cake – ₹1,500
- Photography – ₹4,000
- Catering per plate – ₹250
- College stage decoration – ₹12,000

**2. `check_availability()`**

Checks whether a requested event date is available using predefined sample availability data.

**3. `save_booking()`**

Validates customer booking information using Pydantic and saves the booking details to the Google Sheets worksheet.

**Key Learnings:**

- The `@tool` decorator converts Python functions into LangChain tools.
- Tool descriptions help the AI agent understand their purpose.
- Type hints define the expected input parameters.
- The agent can select an appropriate tool based on the customer's request.
- Python functions perform the actual operations.

### 3. Structured Output and Data Validation Using Pydantic

Used Pydantic to define a structured data model for event bookings.

Created a `Booking` model with the following fields:

| Field | Description |
|---|---|
| name | Customer's name |
| event_type | Type of event |
| guest_count | Number of expected guests |
| event_date | Scheduled event date |
| location | Event location |
| services | List of required services |
| budget | Customer's estimated budget |

**Validation Rules:**

- `guest_count` must be at least 1 using `ge=1`.
- `budget` must be at least 1 using `ge=1`.

**Key Learning:** Pydantic ensures that customer booking details follow the defined data structure and validation rules before they are stored.

### 4. Google Sheets Integration Using gspread

Integrated Google Sheets with Python using the `gspread` library.

Created a spreadsheet named:

**EventEase Customer Bookings**

The spreadsheet stores customer event booking information.

**Stored Information:**

- Customer name
- Event type
- Guest count
- Event date
- Location
- Required services
- Budget
- Estimated service total

**Important Operations:**

- `auth.authenticate_user()` – Authenticates the Google account.
- `gspread.authorize()` – Connects Python with Google Sheets.
- `gc.create()` – Creates a new Google spreadsheet.
- `sh.sheet1` – Accesses the first worksheet.
- `ws.append_row()` – Adds booking information as a new row.

**Key Learning:** Google Sheets can be integrated with Python to store and manage customer booking information without requiring a separate database for this basic implementation.

### 5. Creating the EventEase AI Agent with Tools

Created an AI agent using LangChain's `create_agent()` function.

Integrated the following tools:

- `get_price`
- `check_availability`
- `save_booking`

The agent uses the Groq API with the **GPT-OSS-20B** model.

**Agent Responsibilities:**

- Understand customer event planning requirements.
- Retrieve service prices using the appropriate tool.
- Check the availability of requested event dates.
- Collect customer booking details.
- Validate booking information.
- Save booking records to Google Sheets.
- Respond in simple English or Telugu.

**Key Learning:** The AI agent can understand customer requests, select registered tools, execute Python functions, and use their results to generate appropriate responses.

### 6. Conversation History and Agent Interaction

Implemented conversation history using a Python list.

Created a `chat()` function to manage customer interactions with the AI agent.

**Key Learnings:**

- The `chat()` function accepts customer messages.
- `agent.invoke()` executes the AI agent.
- Previous messages are maintained in the `history` list.
- The agent can use previous conversation messages as context.
- Exception handling provides a user-friendly response when an error occurs.

### 7. Event Booking Request Management

Developed a basic event booking workflow using the AI agent and Google Sheets.

**Workflow:**

1. The customer asks about organizing an event.
2. EventEase AI collects the event requirements.
3. The agent retrieves service prices using `get_price()`.
4. The requested event date is checked using `check_availability()`.
5. The customer provides booking details such as name, event type, guest count, location, services, and budget.
6. The agent requests explicit customer approval before saving.
7. The `save_booking()` tool validates the booking information using Pydantic.
8. The booking information is stored in Google Sheets.
9. The agent provides the booking result to the customer.

**Key Learning:** Combining AI agent tools, structured validation, and Google Sheets makes it possible to develop a simple event booking management assistant.

## ⚙️ Implementation Workflow

```text
             Customer Query
                   |
                   v
             EventEase AI
                   |
                   v
            LangChain Agent
                   |
          +--------+--------+
          |        |        |
          v        v        v
       Pricing  Availability Booking
        Tool       Tool      Tool
          |        |        |
          +--------+--------+
                   |
                   v
             Python Functions
                   |
                   v
            Google Sheets
                   |
                   v
           Customer Response
```

## 🧪 Sample Queries

The following queries can be used to test EventEase AI:

1. What is the price of birthday decoration?
2. What is the price of photography?
3. Is 30 November 2026 available for an event?
4. How much does catering cost for 50 guests?
5. I want to organize a birthday party for 50 guests.
6. What services are available for a college event?
7. Can you help me plan a farewell party?
8. I want to organize a birthday party in Kakinada within ₹30,000.
9. Can you save my event booking details?
10. What information is required to book an event?

## 📚 Key Learnings

- Understood the fundamentals of AI agent tool integration.
- Learned to create custom tools using LangChain's `@tool` decorator.
- Implemented event service pricing and availability checking.
- Used Pydantic for structured booking data validation.
- Integrated Google Sheets using the `gspread` library.
- Created an AI agent using LangChain's `create_agent()`.
- Connected the Groq API using GPT-OSS-20B.
- Maintained conversation history using Python lists.
- Implemented exception handling for agent execution.
- Explored how AI agents can automate basic event management activities.

## 🚀 Future Enhancements

- Integrate a permanent database for managing customer information.
- Add more event services and customizable pricing.
- Implement dynamic event date availability checking.
- Introduce advanced event budget estimation.
- Add vendor and venue management features.
- Generate event quotations and invoices automatically.
- Integrate Google Calendar for event scheduling.
- Develop a user-friendly event management dashboard.
- Support multiple customers and event organizers.
- Implement advanced booking tracking and management.

## 👨‍💻 Project Information

| Detail | Information |
|---|---|
| Project Name | EventEase AI – Smart Event Management Assistant |
| Program | Drive Ready – AI Agents \| One Person Company (OPC) Initiative |
| Department | Department of Technical Training (DoTT) |
| Institution | Aditya University |
| Day | 04 |
| Topic | AI Agent Tools, Structured Output & Google Sheets Integration |

## ✅ Conclusion

Day 4 provided practical experience in building tool-using AI agents with LangChain, validating structured information using Pydantic, and integrating Google Sheets with Python.

Through **EventEase AI – Smart Event Management Assistant**, I learned how an AI agent can retrieve service prices, check event date availability, collect customer requirements, and store booking information using custom Python tools.

This implementation helped me understand how AI agents can interact with external services and support real-world business operations through automation.
