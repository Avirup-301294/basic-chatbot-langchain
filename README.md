# Agentic AI Chatbot - LangGraph Implementation

A modern, modular chatbot application built with **LangGraph** and **Streamlit**. This project demonstrates agentic AI principles with a clean, extensible architecture supporting multiple LLM providers for building intelligent conversational agents.

## Features

- 🤖 **Multi-LLM Support** - Choose from Groq, Google Gemini, OpenAI GPT, and Hugging Face models
- 🎨 **Interactive UI** - Clean, user-friendly Streamlit interface
- 🔌 **LLM Flexibility** - Support for various models with easy extensibility
- 🏗️ **Modular Architecture** - Clean separation of concerns with dedicated modules for graphs, nodes, states, and UI
- 🔐 **Secure Configuration** - API key management and environment variable support
- 📊 **Scalable Design** - Built with LangGraph for easy addition of tools, decision trees, and agentic workflows

## Project Structure

```
basic-chatbot/
├── app.py                          # Entry point for the application
├── requirements.txt                # Project dependencies
├── README.md                       # This file
├── LICENSE                         # Project license
└── src/
    └── langgraphagenticai/
        ├── main.py                 # Main application logic
        ├── state/
        │   └── state.py           # State definitions for the graph
        ├── nodes/
        │   └── basic_chatbot_node.py  # Chatbot node implementation
        ├── graph/
        │   └── graph_builder.py    # LangGraph graph construction
        ├── LLMS/
        │   ├── groqllm.py          # Groq LLM integration
        │   ├── googlellm.py        # Google Gemini LLM integration
        │   ├── openaillm.py        # OpenAI GPT LLM integration
        │   └── huggingfacellm.py   # Hugging Face LLM integration
        └── ui/
            ├── uiconfigfile.ini    # UI configuration file
            ├── uiconfigfile.py     # UI configuration loader
            └── streamlitui/
                ├── loadui.py       # Streamlit UI loader
                └── display_result.py  # Result display component
```

## Installation

### Prerequisites
- Python 3.8+
- API keys for your preferred LLM providers:
  - Groq API key: [https://console.groq.com/keys](https://console.groq.com/keys)
  - Google AI API key: [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
  - OpenAI API key: [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
  - Hugging Face token: [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

### Setup Steps

1. **Clone the repository**
   ```bash
   cd basic-chatbot
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   export GROQ_API_KEY="your-groq-api-key"
   export GEMINI_API_KEY="your-google-api-key"
   export OPENAI_API_KEY="your-openai-api-key"
   export HF_TOKEN="your-huggingface-token"
   ```

## Usage

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Configure the chatbot**
   - Select your preferred LLM provider (Groq, Google, OpenAI, or Hugging Face)
   - Choose a model from the dropdown for your selected provider
   - Enter the required API key for your chosen provider
   - Select a use case (currently "Basic Chatbot" is available)

3. **Chat**
   - Type your message in the chat input box
   - The chatbot will respond using the selected model and provider

## Architecture Overview

### State Management
The application uses **TypedDict-based state** to manage conversation data:
- `messages`: Annotated list of messages in the conversation

### Graph Structure
Built with **LangGraph's StateGraph**:
- **Entry Point**: START node
- **Processing**: BasicChatbotNode that invokes the LLM
- **Exit Point**: END node
- Extensible design allows easy addition of more nodes and conditional routing

### Key Components

**LLM Classes** (`LLMS/`)
- **GroqLLM** - Groq API integration with llama models
- **GoogleLLM** - Google Gemini API integration
- **OpenAILLM** - OpenAI GPT API integration
- **HuggingFaceLLM** - Hugging Face Inference API integration

**GraphBuilder** (`graph/graph_builder.py`)
- Constructs the conversation graph
- Currently supports "Basic Chatbot" use case
- Easily extensible for additional use cases

**BasicChatbotNode** (`nodes/basic_chatbot_node.py`)
- Processes incoming messages
- Invokes the selected LLM for generating responses
- Handles different LLM input formats (chat vs. text)

**LoadStreamlitUI** (`ui/streamlitui/loadui.py`)
- Manages the Streamlit interface
- Handles user configuration and input for multiple providers

## Dependencies

- **langchain** - Language model integration framework
- **langgraph** - Graph-based orchestration for agents
- **langchain-community** - Additional LangChain utilities
- **langchain-core** - Core LangChain functionality
- **langchain_groq** - Groq LLM integration
- **langchain_google_genai** - Google Gemini LLM integration
- **langchain_openai** - OpenAI GPT LLM integration
- **langchain_huggingface** - Hugging Face LLM integration
- **streamlit** - Web UI framework
- **python-dotenv** - Environment variable management
- **beautifulsoup4** - HTML/XML parsing
- **faiss-cpu** - Vector similarity search
- **tavily-python** - Web search integration

See `requirements.txt` for complete dependency list.

## Configuration

### UI Configuration
Edit `src/langgraphagenticai/ui/uiconfigfile.ini` to customize:
- Page title
- Available LLM providers
- Available models per provider
- Use case options

### API Configuration
Set your API keys via environment variables or the Streamlit UI:
- `GROQ_API_KEY` - For Groq models
- `GEMINI_API_KEY` - For Google Gemini models
- `OPENAI_API_KEY` - For OpenAI GPT models
- `HF_TOKEN` - For Hugging Face models

### Supported Models

**Groq:**
- llama-3.1-8b-instant
- llama-3.3-70b-versatile

**Google:**
- gemini-pro

**OpenAI:**
- gpt-3.5-turbo
- gpt-4

**Hugging Face:**
- google/gemma-4-E4B-it

## Future Enhancements

This architecture is designed to be extended with:
- Additional use cases (Web Search Agent, Function Calling Agent, etc.)
- Tool integration (web search, database queries, etc.)
- Memory management (conversation history, semantic memory)
- Multi-turn conversations with context management
- Support for more LLM providers
- Advanced agentic workflows with decision trees


---

**Built with** ❤️ for Agentic AI and LangGraph