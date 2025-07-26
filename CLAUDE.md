# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Web Scraping Utility

- Purpose: This is a web scraping utility to take information off of http://wimble.outlandsheralds.org/ and reformat it for the Outlands SCA wiki.

## Environment Setup

- Python virtual environment: `.venv/` (Windows-style activation)
- Activate environment: `source .venv/Scripts/activate`
- No external dependencies required - uses only Python standard library

## Commands

- Run main script: `python main.py`
- Parse HTML data: The script automatically processes all `.html` files in the `data/` directory

## Architecture

- **main.py**: Core parsing logic that extracts PersonID, Name, and Region data from HTML files using regex patterns
- **data/**: Directory containing HTML files scraped from wimble.outlandsheralds.org
  - `order_of_precedence.html`: Contains individual records with links to PersonID
  - `local_group.html`: Contains group/region information
- **people.csv**: Output file containing extracted structured data (PersonID, Name, Region)

## Data Processing

- Regex pattern: `<strong><a href="individual_record\.php\?PersonID=(\d+)">([^<]+)</a></strong>\s*\(([^)]+)\)`
- Extracts: PersonID (numeric), Name (text), Region (text in parentheses)
- Output sorted by PersonID in ascending order
- CSV format with headers: PersonID, Name, Region

## HTML Parsing Notes

- HTML data may have backslashes \ next to single quotes ' that are displaying. Strip these out in all parsers. They're not necessary.

## Git Guidelines

- Commit messages should be one-liners that don't mention claude