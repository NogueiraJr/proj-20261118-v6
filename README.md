# Token Flow: LLM Fundamentals Lab

A simple, didactic CLI tool to explore LLM concepts and interact with a local AI model (Ollama).

## Overview

This project demonstrates how LLMs work by combining a local knowledge base (SQLite) with a generative AI model (Ollama). It's designed to be lightweight, educational, and easy to run in a Dockerized environment.

## Features

- **Local Concept Store**: Uses SQLite to store core LLM definitions (Attention, Tokens, etc.).
- **AI-Powered Insights**: Uses Ollama (Llama 3.2 1b) to expand on concepts or answer custom queries.
- **Persistent History**: Every query and response is logged for later review.
- **Dockerized**: Runs in a container to ensure consistency.

## Prerequisites

- **Ollama**: Must be installed and running on your host machine.
- **Model**: Pull the 1B model before running:
  ```bash
  ollama pull llama3.2:1b
  ```
- **Docker**: Installed and configured.

## How to Run

1. **Build the image**:
   ```bash
   docker build -t token-flow .
   ```

2. **Run the container**:
   ```bash
   docker run -it --add-host=host.docker.internal:host-gateway token-flow
   ```
   *Note: The `--add-host` flag allows the container to talk to Ollama on your host machine.*

## Project Structure

- `app.py`: Main CLI logic and AI integration.
- `db_manager.py`: SQLite database management and seed data.
- `Dockerfile`: Containerization setup.
- `data/`: (Created at runtime) Stores the SQLite database.

## Technical Notes

- **Language**: Python 3.10
- **Database**: SQLite
- **AI Engine**: Ollama (REST API)
- **Model**: `llama3.2:1b` (optimized for 4GB RAM/VRAM)
