# PCOS Prediction System

A Streamlit app for educational PCOS risk assessment, using clinical,
hormonal and ultrasound data, with a chatbot powered by Ollama.

> For research and educational use only. Not a medical diagnosis.

## Requirements
- Python 3.11
- Ollama (for the chatbot)

## Setup
```bash
git clone https://github.com/vinay-cs245/pcos-PROJECT.git
cd pcos-PROJECT
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.2:3b
```

## Run
```bash
streamlit run app.py
```