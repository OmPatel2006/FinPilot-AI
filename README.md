# FinPilot AI

FinPilot AI is a modular AI-powered financial intelligence
platform combining a self-learning AI agent, personal
finance management, and algorithmic trading simulation.

## Project Modules

1. Self-Learning AI Agent
2. AI-Powered Personal Finance Platform
3. AI-Powered Trading and Backtesting System

## Project Objectives

- Develop a feedback-driven AI agent.
- Measure learning using reproducible benchmarks.
- Analyze financial transactions and spending patterns.
- Develop and evaluate algorithmic trading strategies.
- Support paper trading without risking real money.
- Follow professional software engineering practices.

## Current Status

Phase 1: Self-Learning AI Agent

Currently, the project contains an executable agent skeleton,
an isolated development environment, and automated unit tests.
AI reasoning and learning capabilities are planned.

## Technology Stack

- Python 3.13
- Pytest
- Ruff
- Git and GitHub

## Installation

Create a virtual environment:

    python -m venv .venv

Activate the virtual environment and install dependencies:

    python -m pip install -r requirements-dev.txt

## Run the Application

    python main.py

## Run Tests

    python -m pytest -v

## Code Quality

    ruff check .
    ruff format --check .

## Security

Never commit API keys, credentials, or private financial data.
Development will use synthetic financial data.

## Disclaimer

FinPilot AI is intended for educational and research purposes.
All trading activities will be simulated.

## Author

Om Patel
