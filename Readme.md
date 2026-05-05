# 🛒 Rufus Twin: AI Shopping Assistant

**A lightning-fast, RAG-powered conversational commerce agent built for the 2026 AI Hackathon.**

Rufus Twin is an intelligent shopping assistant that allows users to paste any Amazon product URL and instantly ask nuanced questions about the item. By combining live web scraping with the blazing speed of Groq's Language Processing Units (LPUs), Rufus Twin delivers zero-latency, context-aware answers to help shoppers make informed decisions.

## ✨ Features
* **Live Product Ingestion:** Instantly scrapes and parses Amazon product titles and feature bullet points.
* **Zero-Latency Responses:** Powered by the **Groq API** and the `llama-3.1-8b-instant` model for real-time conversational generation.
* **Context-Aware Reasoning:** Uses Retrieval-Augmented Generation (RAG) principles to answer questions strictly based on the specific product's details.
* **Clean UI:** Built on Streamlit for a fast, responsive, and intuitive user experience.

## 🛠️ Tech Stack
* **Frontend/UI:** Streamlit
* **Backend:** Python
* **Data Extraction:** `requests`, `BeautifulSoup4`
* **LLM Engine:** Groq API (`llama-3.1-8b-instant`)

## 🚀 How to Run Locally

**1. Clone the repository and navigate to the project folder:**
```bash
mkdir rufus_twin
cd rufus_twin

## Set up a virtual environment:-

python3 -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate

## Install dependencies:-

python3 -m pip install streamlit requests beautifulsoup4 groq

## Launch the app:-
python3 -m streamlit run app.py