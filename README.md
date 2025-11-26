# Vietnamese Etymology Explorer
*A lightweight toolkit for extracting and summarizing Vietnamese word origins using Wiktionary + local LLMs.*

This project provides an automated pipeline for exploring the etymology of Vietnamese words. It scrapes linguistic data directly from **Wiktionary**, extracts the **Etymology** section, and sends it to a locally-run LLM (via **Ollama**) to generate a clean, structured, linguistically accurate summary.

## Features

### Wiktionary Scraper (`fetcher.py`)
- Fetches the Vietnamese section of any Wiktionary entry  
- Extracts the **Etymology** subsection whenever available  
- Falls back to the full Vietnamese content if no etymology header exists  
- Cleans and structures scraped data for LLM processing

### LLM-Powered Etymology Analysis
- Runs a local LLM through **Ollama** (e.g., `llama3.2`)  
- Uses a strict JSON schema for etymological details:
  - Source language  
  - Proto-forms  
  - Sino-Vietnamese readings  
  - Semantic origins  
- Ensures the model does *not invent* data not present in the reference

### Linguistic Expertise Baked In
Prompts simulate a specialist in:  
- Proto-Vietic & Proto-Viet-Muong reconstruction  
- Sino-Vietnamese etymology  
- Classical Chinese, Middle Chinese, Old Chinese  
- Chữ Nôm orthography  

### Clean Markdown Output
The notebook generates easy-to-read Markdown summaries ideal for linguistic study or further research.

## Tech Stack

- **Python 3+**
- **Requests**, **BeautifulSoup4**
- **Ollama** (running locally)
- **Llama 3.2** or compatible model
- **OpenAI API format (Ollama-compatible)**
- **Jupyter Notebook**