# RAG on GCP 🔍

A Retrieval-Augmented Generation (RAG) API built with **FastAPI** and **Google Cloud Vertex AI Search (Discovery Engine)**. Upload your documents to Google Cloud Storage, and query them conversationally with AI-generated summaries.

---

## 🧠 How It Works

```
Your Documents (PDF, etc.)
        ↓
Google Cloud Storage Bucket
        ↓
Vertex AI Search indexes & embeds them
        ↓
User sends a query via /chat
        ↓
Vertex AI Search retrieves relevant chunks + generates summary
        ↓
API returns the answer
```

---

## 🗂️ Project Structure

```
RAG-On-GCP/
├── main.py          # FastAPI app & route definitions
├── config.py        # GCP client, constants, serving config
├── retrieval.py     # Conversation creation logic
├── generation.py    # Query rewriting & answer generation
├── .env             # Secret config (never commit this)
├── .env.example     # Template for environment variables
├── .gitignore
└── README.md
```

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/thummar05/RAG-On-GCP.git
cd RAG-On-GCP
```

### 2. Create a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn google-cloud-discoveryengine python-dotenv
```

### 4. Set up environment variables

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

```env
PROJECT_ID=your-gcp-project-id
LOCATION=global
SEARCH_APP_ID=your-search-app-id
DATA_STORE_ID=your-data-store-id
```

### 5. Authenticate with Google Cloud

```bash
gcloud auth application-default login
```

### 6. Run the server

```bash
uvicorn main:app --reload
```

Server runs at: `http://localhost:8000`

---

## 🚀 API Endpoints

### `POST /conversation`
Creates a new conversation session. Returns a `conversation_id` to use in subsequent chat requests.

**Response:**
```json
{
  "conversation_id": "projects/xxx/locations/global/.../conversations/123"
}
```

---

### `POST /chat`
Send a message within an existing conversation.

**Request:**
```json
{
  "conversation_id": "projects/xxx/locations/global/.../conversations/123",
  "query": "What are Raj's skills?"
}
```

**Response:**
```json
{
  "answer": "Raj is a computer engineer with expertise in machine learning..."
}
```

---

## 🛠️ GCP Setup (One-Time)

1. Create a **Google Cloud Storage bucket** and upload your documents
2. Go to **Vertex AI Search** in GCP Console
3. Create a **Data Store** pointing to your GCS bucket
4. Create a **Search App** linked to your data store
5. Copy the `DATA_STORE_ID` and `SEARCH_APP_ID` into your `.env`

---

## 🧩 Tech Stack

| Layer | Technology |
|---|---|
| API Framework | FastAPI |
| Search & RAG | Google Vertex AI Search (Discovery Engine) |
| Document Storage | Google Cloud Storage |
| Auth | GCP Application Default Credentials |


