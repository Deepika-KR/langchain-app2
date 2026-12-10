# 🎓 GEN AI Student Assistant: RAG with LangChain, Gemini & Pinecone

A **Retrieval-Augmented Generation (RAG)** app that answers students' questions about Generative AI using **your own study notes**. It reads a PDF, stores it as vector embeddings in **Pinecone**, finds the most relevant parts for each question, and uses **Google Gemini** to explain the answer in simple, step-by-step English, all through a **Streamlit** web app.

> 💡 Instead of relying only on the model's general knowledge, the assistant answers **from the notes you provide**. If the answer isn't in the notes, it says so.

---

## ✨ Features

- 📄 **PDF knowledge base**: answers come from `documents/gen_ai_notes.pdf`
- ✂️ **Smart chunking**: splits the notes into 1000-character chunks with a 200-character overlap
- 🧠 **Gemini embeddings**: `gemini-embedding-001` with 1536-dimensional vectors
- 🌲 **Pinecone vector database**: creates a serverless index automatically if one doesn't exist
- 🔍 **Semantic search**: finds the top 3 most relevant chunks for every question
- 👩‍🏫 **Trainer-style answers**: simple English, step-by-step explanations, real-world examples, and code explained line by line
- 🛡️ **No made-up answers**: replies *"I could not find this information in the provided knowledge base."* when the notes don't cover the question

---

## 🏗️ How It Works

The project has two stages: **ingestion** (run once) and **question answering** (every time someone asks a question).

### 1️⃣ Ingestion (`ingest.py`)

```
gen_ai_notes.pdf ──► Load PDF ──► Split into chunks ──► Gemini embeddings ──► Store in Pinecone
```

### 2️⃣ Question Answering (`app.py`)

```
Student question
      │
      ▼
Gemini embedding of the question
      │
      ▼
Pinecone ──► Top 3 relevant chunks (context)
      │
      ▼
RAG prompt (context + question) ──► Gemini LLM ──► Student-friendly answer
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Python](https://www.python.org/) | Programming language |
| [LangChain](https://www.langchain.com/) | RAG pipeline, prompts, loaders, and text splitting |
| [Google Gemini](https://ai.google.dev/) | LLM and embeddings |
| [Pinecone](https://www.pinecone.io/) | Vector database |
| [PyPDF](https://pypi.org/project/pypdf/) | PDF loading |
| [Streamlit](https://streamlit.io/) | Web interface |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Loads API keys from `.env` |

---

## 📁 Project Structure

```
langchain-app2/
├── app.py              # Streamlit UI
├── rag_service.py      # RAG logic: retrieve context → build prompt → get answer
├── prompts.py          # "GEN AI Trainer" prompt template
├── llm.py              # Gemini LLM, embeddings, and Pinecone vector store setup
├── vector_store.py     # Pinecone retriever (top k = 3)
├── ingest.py           # Loads the PDF, splits it, embeds it, and uploads it to Pinecone
├── config.py           # API keys and model settings
├── documents/
│   └── gen_ai_notes.pdf  # Knowledge base
├── requirements.txt    # Python dependencies
└── .env                # Your API keys (create this yourself, never commit it!)
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A [Google Gemini API key](https://aistudio.google.com/app/apikey)
- A [Pinecone account and API key](https://app.pinecone.io/) (the free tier works)

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/langchain-app2.git
cd langchain-app2
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_INDEX_NAME=gen-ai-notes
```

> Pinecone index names must use **lowercase letters, numbers, and hyphens** only.

### 5. Ingest the PDF into Pinecone (run once)

```bash
python ingest.py
```

This creates the Pinecone index (1536 dimensions, cosine similarity, AWS `us-east-1`) if it doesn't exist yet, then uploads the chunks from the PDF. You should see:

```
Index created successfully.
Total pages: ...
Total chunks: ...
Documents successfully stored in Pinecone.
```

### 6. Run the app

```bash
streamlit run app.py
```

The app opens at **http://localhost:8501**. Type a question and click **Ask**.

---

## 💡 Example Questions

```
What is Generative AI?
Explain RAG in simple terms.
What are embeddings?
What is a vector database?
```

> The answers depend on what's in `gen_ai_notes.pdf`. Questions outside the notes get the "could not find" reply.

---

## 📚 Using Your Own Notes

1. Put your PDF in the `documents/` folder.
2. Update the file path in `ingest.py`:
   ```python
   loader = PyPDFLoader("documents/your_notes.pdf")
   ```
3. Run `python ingest.py` again.

> ⚠️ Each time you run `ingest.py`, it **adds** the chunks to the index again, which can create duplicates. To start fresh, delete the index in the Pinecone console (or use a new `PINECONE_INDEX_NAME`) before running it.

---

## ⚙️ Configuration

The settings are in `config.py`:

| Setting | Default | Description |
|---------|---------|-------------|
| `LLM_MODEL` | `gemini-3.8-flash` | Gemini model that writes the answers |
| `EMBEDDING_MODEL` | `gemini-embedding-001` | Model used to create the vectors |
| `EMBEDDING_DIMENSION` | `1536` | Vector size (must match the Pinecone index) |

Other settings you can change:

- **Chunk size / overlap**: `chunk_size` and `chunk_overlap` in `ingest.py`
- **Number of retrieved chunks**: `search_kwargs={"k": 3}` in `vector_store.py`
- **Answer style**: the rules in `prompts.py`

> If you change `EMBEDDING_DIMENSION`, delete the old Pinecone index and run `ingest.py` again, because the index dimension can't be changed after it's created.

---

## 🔒 Security

Never commit your `.env` file. Add a `.gitignore`:

```gitignore
.env
venv/
__pycache__/
.idea/
```

---

## 🔮 Ideas for Improvement

- Upload PDFs directly from the Streamlit UI
- Show the source page numbers for each answer
- Add chat history so students can ask follow-up questions
- Stream answers word by word
- Support multiple PDFs and other file types (DOCX, TXT)

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork the repo and open a pull request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If this project helped you learn RAG, give it a star!
