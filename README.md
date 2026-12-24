# 🔬 LangChain Multi-Agent Researcher

An AI research assistant built with **LangChain**, **Google Gemini**, **Tavily** and **Streamlit**. Give it a topic and a pipeline of specialised agents searches the web, reads the best sources, writes a structured report, and then critiques its own work.

---

## 📸 Screenshots

<table>
  <tr>
    <td align="center"><img src="screenshots/img1.png" alt="Home screen" width="100%"><br><sub><b>1.</b> Start a new research</sub></td>
    <td align="center"><img src="screenshots/img2.png" alt="Generated report" width="100%"><br><sub><b>2.</b> Generated research report</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="screenshots/img3.png" alt="Critic evaluation" width="100%"><br><sub><b>3.</b> Critic evaluation</sub></td>
    <td align="center"><img src="screenshots/img4.png" alt="Sources and scraped content" width="100%"><br><sub><b>4.</b> Sources and scraped content</sub></td>
  </tr>
</table>

---

## ✨ Features

- 🔎 **Search Agent** finds recent, relevant sources with the Tavily Search API.
- 📖 **Reader Agent** picks the best URLs and extracts their content (Trafilatura → Readability → BeautifulSoup, with Tavily Extract as a fallback).
- ✍️ **Writer Chain** turns the gathered research into a structured report: introduction, key findings, conclusion and sources.
- 🧐 **Critic Chain** scores the report out of 10 and flags weaknesses, unsupported claims and missing citations.
- 📥 Download the final report, or the complete notes (report, critique, search results and scraped content), as Markdown.
- ⚙️ Each stage has its own model setting, so you can swap models per agent.

---

## 🧩 How It Works

```text
   Topic
     │
     ▼
┌──────────────┐   URLs + snippets   ┌──────────────┐
│ Search Agent │ ──────────────────► │ Reader Agent │
│   (Tavily)   │                     │  (scraper)   │
└──────────────┘                     └──────┬───────┘
                                            │ scraped content
                                            ▼
                                     ┌──────────────┐
                                     │ Writer Chain │
                                     └──────┬───────┘
                                            │ report
                                            ▼
                                     ┌──────────────┐
                                     │ Critic Chain │
                                     └──────┬───────┘
                                            ▼
                       Report + Critic feedback + Sources
```

| Stage | Type | Tool / Prompt |
|-------|------|---------------|
| Search | LangChain agent | `search_tool` (Tavily) |
| Reader | LangChain agent | `scrape_tool` (requests + Trafilatura / Readability / BeautifulSoup, Tavily Extract fallback) |
| Writer | Prompt → LLM → parser chain | `WRITER_PROMPT` |
| Critic | Prompt → LLM → parser chain | `CRITIC_PROMPT` |

---

## 🛠️ Tech Stack

| Technology | Description |
|------------|-------------|
| 🐍 Language | Python 3.10+ |
| 🧠 LLM | Google Gemini (`langchain-google-genai`) |
| 🔗 Framework | LangChain |
| 🔍 Search & Extract | Tavily |
| 🕸️ Scraping | Trafilatura, readability-lxml, BeautifulSoup, requests |
| 🎨 Frontend | Streamlit |

---

## 🚀 Project Setup

### 1. Clone the Repository

```bash
git clone https://github.com/IrfanKpm/langchain-multiagent-researcher.git
cd langchain-multiagent-researcher
```

### 2. Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys 🔑

Create a `.env` file from the template.

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Then add your keys:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

> **Note:** Never commit your `.env` file or expose your API keys publicly.

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open your browser at:

```text
http://localhost:8501
```

Enter a research topic, click **Generate Research Report**, and wait while the agents search, read, write and review.

---

## ⚙️ Configuration

Models are set per stage in `src/config/settings.py`:

```python
RESEARCH_MODEL = "..."   # Search agent
READER_MODEL   = "..."   # Reader agent
WRITER_MODEL   = "..."   # Writer chain
CRITIC_MODEL   = "..."   # Critic chain
```

Change any of them to use a different Gemini model for that stage. Report structure and critique criteria can be edited in `src/config/prompts.py`.

---

## 📂 Project Structure

```text
langchain-multiagent-researcher/
│
├── app.py                    # Streamlit UI
├── requirements.txt          # Project dependencies
├── .env.example              # Example environment variables
├── screenshots/              # README screenshots (img1.png – img4.png)
│
└── src/
    ├── agents/
    │   └── agents.py         # Search agent, reader agent, writer & critic chains
    ├── config/
    │   ├── models.py         # Gemini LLM factory
    │   ├── prompts.py        # Writer and critic prompts
    │   └── settings.py       # Env loading, API keys, model names
    ├── pipelines/
    │   └── pipeline.py       # run_research_pipeline(): orchestrates all 4 stages
    └── tools/
        └── tools.py          # search_tool and scrape_tool
```

---

## 🔐 Environment Variables

| Variable | Description |
|----------|-------------|
| `GEMINI_API_KEY` | Google Gemini API key |
| `TAVILY_API_KEY` | Tavily API key |

> **Security:** The `.env` file contains sensitive credentials and is git-ignored. Only `.env.example` with placeholder values should be committed.