# AI Store Support Agent

## Project Overview

This project implements an AI-powered customer support agent for an online store.

The agent receives customer questions, decides which tools to call, chains tool calls when required, and returns customer-friendly responses.

The system does not fabricate information and handles invalid requests gracefully.

---

## Features

* Order tracking
* Product lookup
* Cheaper alternative suggestions
* Tool chaining
* Error handling
* Logging
* Streamlit web interface

---

## Available Tools

### get_order(order_id)

Returns order information.

### get_product(product_id)

Returns product information.

### search_products(query)

Searches products using keywords.

---

## Example Questions

Where is order ORD-1002?

Is there a cheaper alternative to order ORD-1002?

Where is order ORD-9999?

---

## Tech Stack

* Python
* Streamlit
* JSON
* Logging

---

## Run Locally

Install dependencies:

pip install -r requirements.txt

Start app:

streamlit run app.py

---

## Design Decisions

* Separate tools from agent logic
* Added logging for traceability
* Friendly responses instead of raw output
* Graceful handling of missing data
