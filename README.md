# 🔎 Researchy — Multi-Agent AI Research Workspace

Researchy is a **multi-agent AI research application** built with **LangChain, Mistral AI, Tavily, and Streamlit**.

It takes a research topic and runs it through a four-stage workflow:

1. **Search Agent** — finds current and relevant web sources.
2. **Reader Agent** — opens a relevant URL and extracts useful evidence.
3. **Writer Chain** — turns the gathered evidence into a structured research report.
4. **Critic Chain** — reviews the report and gives a score, strengths, weaknesses, and a final verdict.

The Streamlit interface provides a focused research workspace where users can submit topics, inspect the generated report, review the critic feedback, view research evidence, download the report, and revisit recent research runs.

---

## ✨ Features

- 🔍 Web research using **Tavily**
- 📖 Web-page reading and text extraction
- 🤖 Multi-agent workflow with **LangChain**
- 🧠 **Mistral AI** for research writing and critique
- 📝 Structured report generation
- ⭐ Automatic critic score out of 10
- ✅ Strengths and areas-for-improvement feedback
- 📚 Research evidence inspection
- ⬇️ Download generated reports as Markdown
- 🕘 In-session research history
- 🌐 Modern Streamlit user interface

---

# 📸 Project Screenshots



## Home / Research Workspace

<img width="1775" height="1272" alt="image" src="https://github.com/user-attachments/assets/475ffe14-fd04-4cbe-8d5e-b7f00a4596f8" />



## Generated Report

<img width="1851" height="1266" alt="image" src="https://github.com/user-attachments/assets/963a3fb5-e3f0-4f6b-a36e-4fa2972fafc2" />



## Research Evidence

<img width="1728" height="1193" alt="image" src="https://github.com/user-attachments/assets/29b5d157-dcae-4008-bbba-1c8577994c00" />
## Critic Review

<img width="1421" height="1252" alt="image" src="https://github.com/user-attachments/assets/2d8e18cf-d86d-40f8-ace0-9da8823c1cb8" />


## 🏗️ Architecture

```text
User Research Topic
        │
        ▼
┌─────────────────┐
│   Search Agent  │
│     Tavily      │
└────────┬────────┘
         │
         ▼
   Search Results
         │
         ▼
┌─────────────────┐
│   Reader Agent  │
│ URL + Beautiful │
│      Soup        │
└────────┬────────┘
         │
         ▼
 Extracted Evidence
         │
         ▼
┌─────────────────┐
│   Writer Chain  │
│    Mistral AI   │
└────────┬────────┘
         │
         ▼
 Structured Report
         │
         ▼
┌─────────────────┐
│   Critic Chain  │
│    Mistral AI   │
└────────┬────────┘
         │
         ▼
 Score + Feedback
         │
         ▼
 Streamlit Results
```

---

## 🔄 Research Workflow

### 1. Search Agent

The search agent uses Tavily to find recent and relevant web sources for the user's topic.

It returns information such as:

- Source title
- URL
- Search snippet

### 2. Reader Agent

The reader agent selects a relevant URL from the search results and scrapes readable page content.

The scraper removes common non-content elements such as:

- Scripts
- Styles
- Navigation
- Headers
- Footers

### 3. Writer Chain

The writer chain receives both:

- Search results
- Scraped page content

It then produces a structured report containing:

- Introduction
- Key Findings
- Conclusion
- Sources

### 4. Critic Chain

The critic reviews the report and returns:

```text
Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
...
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web user interface |
| LangChain | Agent and chain orchestration |
| Mistral AI | Research writing and critique |
| Tavily | Web search |
| Requests | Fetching web pages |
| BeautifulSoup | Extracting readable webpage text |
| python-dotenv | Loading environment variables |

---

## 📁 Project Structure

```text
researchy/
│
├── app.py
├── agents.py
├── pipeline.py
├── tools.py
│
├── screenshots/
│   ├── home.png
│   ├── pipeline.png
│   ├── report.png
│   ├── critic-review.png
│   └── evidence.png
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/researchy.git
cd researchy
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Git Bash / macOS / Linux

```bash
source venv/bin/activate
```

For Git Bash on Windows, you may need:

```bash
source venv/Scripts/activate
```

### 3. Install dependencies

If you have a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

A typical dependency set for this project includes:

```text
streamlit
python-dotenv
langchain
langchain-core
langchain-mistralai
tavily-python
requests
beautifulsoup4
rich
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root:

```env
MISTRAL_API_KEY=your_mistral_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

Do **not** commit your real `.env` file to GitHub.

You can safely provide a `.env.example` file:

```env
MISTRAL_API_KEY=
TAVILY_API_KEY=
```

---

## ▶️ Run the Application

Start the Streamlit app:

```bash
streamlit run app.py
```

Streamlit will normally open the project locally at:

```text
http://localhost:8501
```

---

## 🧪 Example Research Topics

Try topics such as:

```text
How are AI agents changing software engineering jobs?
```

```text
What are the latest applications of CRISPR gene editing?
```

```text
How are LLM agents being used in 2026?
```

```text
What is the impact of artificial intelligence on the job market?
```

---

## 🧩 Main Components

### `agents.py`

Defines the AI components:

- Search agent
- Reader agent
- Writer chain
- Critic chain

The project uses `mistral-medium-latest` as the language model.

### `tools.py`

Provides the tools used by the agents:

- `web_search()` — searches the web using Tavily.
- `scrape_url()` — downloads and extracts readable webpage text.

### `pipeline.py`

Coordinates the complete workflow:

```text
Search
  ↓
Read
  ↓
Write
  ↓
Critique
```

The pipeline stores intermediate results including:

- Search result
- Scraped content
- Final report
- Critic report

### `app.py`

Provides the Streamlit interface, including:

- Research topic input
- Suggested topics
- Research pipeline display
- Report tab
- Critic review tab
- Evidence tab
- Report download
- Recent research history

---

## 🔮 Possible Future Improvements

- 🔗 Read and compare multiple sources instead of one page
- 📑 Add inline citations to generated reports
- 🔁 Add an automatic writer → critic → revision loop
- 🧠 Add research memory between sessions
- 💾 Persist research history to a database
- 📄 Export reports to PDF
- 📊 Add source-quality scoring
- 🔎 Add configurable search depth
- 🧾 Add citation validation
- 🤝 Add additional specialized research agents
- ☁️ Deploy with Streamlit Community Cloud or another cloud provider

---

## ⚠️ Limitations

- Web pages that block automated requests may not be readable by the scraper.
- The current reader workflow focuses on a selected relevant URL rather than deeply analyzing every search result.
- AI-generated reports should be reviewed before being used for high-stakes academic, professional, legal, medical, or financial decisions.
- The quality of the final report depends on the quality of the retrieved sources.

---



## 👨‍💻 Author

**Asiful Alam Sami**

GitHub: `https://github.com/shadows12-star`

---

## ⭐ Support

If you find Researchy useful, consider giving the repository a ⭐.

**Researchy — Search. Read. Write. Critique.**
