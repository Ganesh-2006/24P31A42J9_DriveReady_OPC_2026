# Day 7 – BrightPage Stationery & Office Supplies

An order-processing assistant built with LangChain, LangGraph, Groq and Pydantic. It extracts a stationery order from a customer's message, pauses for the store owner's approval, and saves the order only after approval.

## Project Overview

BrightPage Stationery & Office Supplies uses a human-in-the-loop workflow to process customer orders. The customer provides the required stationery, quantity, delivery or pickup preference, and requested date. The application structures and validates the order, calculates its price, and asks the owner to approve or decline it.

## Features

- Extracts structured order details from natural-language customer messages.
- Validates the order using a Pydantic model and a fixed stationery catalogue.
- Calculates subtotal, discount, delivery fee and final total.
- Pauses the LangGraph workflow for owner approval.
- Saves approved orders to `data/orders.csv`.
- Does not save an order when the owner declines it.
- Uses a separate LangGraph thread for each order in the interactive application.
- Includes tests for approval, rejection, invalid catalogue items and the interrupt/resume behaviour.

## Technologies Used

- Python
- LangChain
- LangChain-Groq
- LangGraph
- Pydantic
- python-dotenv
- CSV for order storage

## Project Structure

```text
DAY7/
│
├── app.py             # Interactive command-line application
├── graph.py           # LangGraph workflow and order validation
├── tools.py           # Groq model, catalogue, pricing and CSV saving
├── test_graph.py      # Automated workflow tests
├── requirements.txt   # Python dependencies
├── .env               # Groq API key (create this file yourself)
└── data/
    └── orders.csv     # Created automatically when an order is approved
```

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Add your Groq API key

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Do not upload your `.env` file or expose your API key on GitHub.

### 3. Run the application

```bash
python app.py
```

Enter a customer order when prompted. The system will extract the order details and display a summary for the store owner. Enter `yes` to approve or `no` to decline. Type `quit` to exit.

## Workflow

1. **Sales node:** Uses the Groq model with the Pydantic `StationeryOrder` schema to extract and validate the customer's order. It then calculates the order totals.
2. **Owner approval node:** Uses LangGraph's `interrupt()` to pause the workflow and request a yes/no decision.
3. **Conditional routing:** Sends approved orders to Operations and declined orders to the Decline node.
4. **Operations node:** Saves the approved order to `data/orders.csv` and returns a confirmation.
5. **Decline node:** Returns a polite message without saving the order.

```text
START
  |
Sales – extract, validate and calculate
  |
Owner approval – interrupt and wait
  |
  +---- Yes ----> Operations – save CSV ----> END
  |
  +---- No -----> Decline – no CSV write ---> END
```

## Catalogue and Pricing

The catalogue contains the ten stationery items defined in `graph.py`. Their sample prices are maintained in `tools.py` under `STATIONERY_CATALOGUE` so they can be edited in one place.

The generated `tools.py` currently uses these starter pricing rules:

- A 5% discount applies when the item subtotal is at least ₹1,000.
- Home delivery costs ₹50.
- Store pickup has no delivery fee.

These are configurable starter values because the supplied project files did not include exact prices or pricing rules. Replace them with the values provided by your instructor if they differ.

## Run the Tests

```bash
python test_graph.py
```

The test script checks:

- **YES path:** the approved order is saved to the CSV file.
- **NO path:** the declined order is not saved.
- **Invalid item:** an item outside the catalogue is rejected before owner approval.
- **Break-it-on-purpose explanation:** demonstrates why `save_order()` must remain in the Operations node after the approval interrupt. This scenario is explained by the test script and is not executed.

The tests call the Groq model through the graph, so a valid `GROQ_API_KEY` and internet connection are required.

## Important Notes

- `InMemorySaver` stores graph checkpoint state in memory; it is not permanent conversation or order storage.
- Approved order records are stored separately in `data/orders.csv`.
- The application uses a unique thread ID for each order.
- The CSV file and `data/` folder are created automatically when the first approved order is saved.
- Keep `save_order()` in the Operations node. Saving before `interrupt()` can write an order before approval and may cause duplicate writes when the graph resumes.

## Learning Outcome

This project demonstrates structured output with Pydantic, state management with LangGraph, human-in-the-loop approval using interrupts, conditional graph routing, checkpointing, and persistent CSV order records.
