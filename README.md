# LLM Dataset Explainer

This project is a **local LLM-powered dataset explainer** using Ollama.  
It takes a CSV dataset, profiles it, and uses a local LLM to generate insights.

---

## Features

- Works fully **offline** after downloading the model
- Uses **Ollama + Llama 3.1** (or `phi3` for lightweight)
- Easy to run and reproduce

---

## Project Structure

LLM-dataset-explainer/
├── app.py         # main app
├── llm_engine.py  # LLM interaction logic
├── prompts.py     # system prompts
├── data/          # sample datasets
├── venv/          # virtual environment (ignored)
├── requirements.txt
├── .gitignore
└── README.md


