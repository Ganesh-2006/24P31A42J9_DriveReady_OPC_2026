"""Shared tools for BrightPage Stationery & Office Supplies (Day 7)."""

import csv
import os
from datetime import datetime

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Set GROQ_API_KEY in your .env file or environment before running the app.
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
)

# Starter catalogue. Update these sample prices if your assignment specifies
# different prices. The item names must match the Literal values in graph.py.
STATIONERY_CATALOGUE = {
    "spiral notebook (200 pgs)": 80.0,
    "a4 copier paper ream (500 sheets)": 250.0,
    "gel pen pack (10 pens, blue/black)": 120.0,
    "pastel highlighter set (6 colors)": 180.0,
    "heavy-duty stapler + pins": 220.0,
    "sticky notes pack (400 sheets)": 150.0,
    "geometry box set": 140.0,
    "whiteboard marker set (4 colors)": 160.0,
    "permanent marker (black)": 35.0,
    "clear file folder (pack of 5)": 100.0,
}

DISCOUNT_THRESHOLD = 1000.0
DISCOUNT_RATE = 0.05
HOME_DELIVERY_FEE = 50.0


def calculate_order_totals(item: str, qty: int, delivery_type: str) -> dict:
    """Calculate subtotal, discount, delivery fee and final order total."""
    if item not in STATIONERY_CATALOGUE:
        raise ValueError(f"Item is not available in the catalogue: {item}")
    if not isinstance(qty, int) or qty < 1:
        raise ValueError("Quantity must be a positive whole number.")
    if delivery_type not in ("home_delivery", "store_pickup"):
        raise ValueError("Delivery type must be home_delivery or store_pickup.")

    subtotal = STATIONERY_CATALOGUE[item] * qty
    discount = round(subtotal * DISCOUNT_RATE, 2) if subtotal >= DISCOUNT_THRESHOLD else 0.0
    delivery_fee = HOME_DELIVERY_FEE if delivery_type == "home_delivery" else 0.0
    total = round(subtotal - discount + delivery_fee, 2)

    return {
        "unit_price": STATIONERY_CATALOGUE[item],
        "subtotal": round(subtotal, 2),
        "discount": discount,
        "delivery_fee": delivery_fee,
        "total": total,
    }


def save_order(order: dict, file_path: str = "data/orders.csv") -> None:
    """Append one owner-approved order to a CSV file."""
    os.makedirs(os.path.dirname(file_path) or ".", exist_ok=True)

    fields = [
        "timestamp",
        "customer_name",
        "item",
        "qty",
        "unit_price",
        "subtotal",
        "discount",
        "delivery_type",
        "delivery_fee",
        "delivery_date",
        "notes",
        "total",
    ]

    file_exists = os.path.isfile(file_path) and os.path.getsize(file_path) > 0
    row = {key: order.get(key, "") for key in fields}
    row["timestamp"] = datetime.now().astimezone().isoformat(timespec="seconds")

    with open(file_path, "a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fields)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)
