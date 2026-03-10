# CLAUDE.md

## Project Overview

This repository is a beginner-friendly AI-assisted data analysis project.

The goal is to build a small NSW Property Analyst tool that answers questions about NSW property data using Python and CSV files.

## Project Structure

- `data/` contains raw datasets
- `src/` contains Python source code
- `outputs/` contains generated charts and reports
- `tests/` contains test files

## Current project architecture:

src/
  data_loader.py   -> loads datasets
  analysis.py      -> contains analysis functions
  main.py          -> application entrypoint

data/
  property_data.csv


## Working Rules

- Keep the project simple and beginner-friendly
- Explain code changes clearly
- Prefer small, incremental changes over large rewrites
- Keep data loading separate from analysis logic
- Do not invent numeric results; calculations must come from code
- Use clear file names and simple Python structure

## Development Approach

When making changes:
1. Explain what is being changed
2. Keep responsibilities separated by file
3. Prefer readability over cleverness
4. Help the user learn system design, Git, and Python fundamentals