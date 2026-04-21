# 🤖 Multi-Agent Research Pipeline with LangGraph

This project implements a **multi-agent AI system** using LangGraph where multiple agents collaborate to generate a research report.

---

## 🚀 Features

* ✅ Multi-agent workflow (Planner, Searcher, Summarizer, Critic, Writer)
* ✅ State-based execution using LangGraph
* ✅ Iterative improvement (revision loop)
* ✅ Final report generation
* ✅ LLM-powered agents

---

## 📂 Project Structure

```bash
multi-agent-langgraph/
│── main.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Setup

### 1. Clone Repo

```bash
git clone https://github.com/summykumari567/multi-agent-langgraph.git
cd multi-agent-langgraph
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Add API Key

Edit `main.py`:

```python
client = OpenAI(api_key="YOUR_API_KEY")
```

---

## ▶️ Run

```bash
python main.py
```

---

## 🧠 How It Works

1. **Planner** → creates research plan
2. **Searcher** → gathers sources
3. **Summarizer** → summarizes content
4. **Critic** → evaluates summary
5. **Writer** → generates final report

If score < 0.8 → system loops for improvement.

---

## 🔄 Workflow

Planner → Searcher → Summarizer → Critic → (Loop or Writer) → END

---

## 🔥 Real Use Cases

* 📚 Automated research reports
* 🧑‍💻 AI research assistants
* 📰 Content generation pipelines
* 🏢 Business intelligence reports

---

## 📦 Requirements

```txt
langgraph
openai
```

---

## ⚠️ Notes

* Replace dummy search with real API (SerpAPI / Tavily)
* Improve critic scoring for better results
* Add memory for advanced workflows

---

## 👩‍💻 Author

**Summy Kumari**
GitHub: https://github.com/summykumari567

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
