# DevInsight AI Lite — Week 01 (Python Foundations)

A small Python utility that loads software issue records from JSON, validates them, searches by ID, sorts by priority, and prints a summary.

## Student Info
- **Name:** محمد (Mohammad)
- **GitHub Username:** Mohammadziyad
- **Repository Link:** https://github.com/Mohammadziyad/mmm

## Project Files
- `src/models.py`: Defines the `Issue` class and validation rules.
- `src/processor.py`: Handles loading, duplicate detection, search, sorting, and summary.
- `src/main.py`: Entry point to run the tool.
- `sample-data/issues.json`: Valid and invalid sample records for testing.

## Setup & How to Run
1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\activate
   # Mac / Linux:
   source .venv/bin/activate