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

1-2 minute demo video: https://www.loom.com/share/83d7e31856db46999ea25c6a9613d6f4
