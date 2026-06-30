# Student Assistant Chatbot

A Python-based student support chatbot built with regular expressions, JSON intent configuration, basic NLP preprocessing, pandas logging and matplotlib visualisation.

## Features

- Regex-based intent recognition
- External `intents.json` file for patterns and responses
- Basic NLP preprocessing including lowercase conversion, punctuation removal, stopword removal and simple stemming
- Remembers user name, module and deadline during a session
- Logs user inputs, cleaned inputs and detected intents using pandas
- Generates an intent usage chart using matplotlib
- Includes both a Jupyter Notebook version and a Python script version

## Tech Stack

- Python
- Jupyter Notebook
- JSON
- Regular expressions
- pandas
- matplotlib

## How to Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Python script:

```bash
python student_assistant_chatbot.py
```

Or open the notebook:

```bash
jupyter notebook Student_Assistant_Chatbot.ipynb
```

## Example Inputs

```text
hello
my name is Abbas
module CM2015
deadline for CM2015 is 20 Dec 2025
deadline
study tips
quit
```

## Project Purpose

This project demonstrates chatbot fundamentals, structured JSON data, regular-expression matching, simple text preprocessing, session memory, data logging and visualisation.
