# 📖 LangGraph and Streamlit Story Generator

A creative story generation application built with **Streamlit** and **LangChain**, powered by **Groq's LLaMA 3.3 70B** model.

## ✨ Features

- 🎭 **Mood-based story generation** (sad, happy, dark, rosy)
- 🤖 **AI-powered** using LangChain and Groq LLM
- 🎨 **Interactive UI** with Streamlit
- ⚡ **Fast inference** with Groq's optimized infrastructure
- 🔗 **Chained prompts** for title generation + story writing

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Groq API key ([Get one here](https://console.groq.com/keys))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ddamuliracharles/Langgraph-and-streamlit-application.git
   cd Langgraph-and-streamlit-application
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your Groq API key:
   ```
   GROQ_API_KEY=your_actual_api_key_here
   ```

5. **Run the app**
   ```bash
   streamlit run main.py
   ```

The app will open in your browser at `http://localhost:8501`

## 📝 Usage

1. Enter a **story title** (max 20 characters) in the sidebar
2. Select a **mood** for your story (sad, happy, dark, or rosy)
3. Watch the AI generate a creative story based on your inputs!

## 🏗️ Architecture

The app uses a **LangChain chain** that:
1. Generates a creative title from the topic
2. Uses that title + mood to write a full story
3. Returns the final story to the Streamlit UI

```python
chain = (
    title_prompt 
    | llm 
    | StrOutputParser() 
    | story_prompt 
    | llm 
    | StrOutputParser()
)
```

## 🛠️ Tech Stack

- **[Streamlit](https://streamlit.io/)** - Web UI framework
- **[LangChain](https://python.langchain.com/)** - LLM orchestration
- **[Groq](https://groq.com/)** - LLM inference (LLaMA 3.3 70B)
- **[Python-dotenv](https://pypi.org/project/python-dotenv/)** - Environment management

## 📦 Project Structure

```
.
├── main.py                 # Streamlit UI
├── langchainhelper.py      # LangChain chain logic
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

**Charles Ddamulira**
- GitHub: [@ddamuliracharles](https://github.com/ddamuliracharles)

---

**Note:** You need a valid Groq API key to run this application. The free tier provides generous limits for testing and development.
