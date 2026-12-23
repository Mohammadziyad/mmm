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
   
   
   ## Team Members
- Student Name: محمد زياد جرو — GitHub: @Mohammadziyad

## Run Instructions (Week 01)
- Run from repository root: `python src/main.py`
- Modules: `src/models.py`, `src/processor.py`, `src/main.py`

## Week 02 — Requirements & Design
- Design document: [requirements-and-design.md](docs/week-02/requirements-and-design.md)
