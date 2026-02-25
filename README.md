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

---

## Setup Instructions

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/llm-dataset-explainer.git
cd llm-dataset-explainer
```

### 2. Create and Activate Python environment

```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```
python3 -m pip install -r requirements.txt
```

### 4. Download and install Ollama and run server

4.1 Download Ollama: https://ollama.com/download￼
4.2 Start the Ollama server:

```
ollama serve
ollama pull llama3.1   # or phi3 for lightweight
```

### 5. Run the app

```
python3 app.py
```
The app will load the dataset, profile it, and generate insights using the local LLM.



   


