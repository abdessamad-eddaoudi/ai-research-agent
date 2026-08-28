# AI Investment Research Agent

## Problem

Investment research requires collecting information from multiple sources, analyzing financial and market data, and synthesizing the findings into a structured report.

Doing this manually is time-consuming and repetitive.

## Solution

This system automates the investment research workflow using an AI agent.

It searches for relevant information, collects and processes external data, analyzes the information using an LLM, and generates a structured investment research report.

## Workflow

1. User provides an investment research request
2. System searches for relevant information
3. Relevant data is collected through web scraping
4. Raw data is cleaned and processed
5. The LLM analyzes the collected information
6. Findings are synthesized into an investment research report
7. The final report is delivered to the user

## Architecture

User Query
     ↓
   Search
     ↓
  Scraping
     ↓
 Processing
     ↓
 LLM Analysis
     ↓
   Report
     ↓
  Delivery

## Project Structure

AI-Investment-Research-Agent/
│
├── delivery/       # Final output and delivery
├── llm/            # LLM integration and analysis
├── processing/     # Data cleaning and processing
├── report/         # Research report generation
├── scraping/       # Web data collection
├── search/         # Information retrieval
├── utils/          # Utility functions
│
├── main.py         # Main application
└── test.py         # Tests

## Tech Stack

- Python
- LLMs
- Web Search
- Web Scraping
- Data Processing
- AI Agents

## Output

The agent generates structured investment research based on the information collected during the research process, helping users analyze companies and investment opportunities more efficiently.

## Demo

2–3 minute demo video: Coming soon
