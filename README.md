# Agentic AI Chatbot - LangGraph Implementation

A modern, modular chatbot application built with **LangGraph** and **Streamlit**. This project demonstrates agentic AI principles with a clean, extensible architecture designed for building intelligent conversational agents.

## Features

- 🤖 **Intelligent Chatbot** - Powered by Groq LLM with low-latency inference
- 🎨 **Interactive UI** - Clean, user-friendly Streamlit interface
- 🔌 **LLM Flexibility** - Support for multiple Groq models with easy extensibility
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
        │   └── groqllm.py          # Groq LLM integration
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
- A Groq API key (get one at [https://console.groq.com/keys](https://console.groq.com/keys))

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
   ```

## Usage

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Configure the chatbot**
   - Select your preferred LLM (currently Groq is supported)
   - Choose a Groq model from the dropdown
   - Enter your Groq API key
   - Select a use case (currently "Basic Chatbot" is available)

3. **Chat**
   - Type your message in the chat input box
   - The chatbot will respond using the selected model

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

**GroqLLM** (`LLMS/groqllm.py`)
- Initializes ChatGroq client with user-provided API key
- Manages model selection and configuration

**GraphBuilder** (`graph/graph_builder.py`)
- Constructs the conversation graph
- Currently supports "Basic Chatbot" use case
- Easily extensible for additional use cases

**BasicChatbotNode** (`nodes/basic_chatbot_node.py`)
- Processes incoming messages
- Invokes the LLM for generating responses

**LoadStreamlitUI** (`ui/streamlitui/loadui.py`)
- Manages the Streamlit interface
- Handles user configuration and input

## Dependencies

- **langchain** - Language model integration framework
- **langgraph** - Graph-based orchestration for agents
- **langchain-community** - Additional LangChain utilities
- **langchain_groq** - Groq LLM integration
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
- Available LLM options
- Available models per LLM
- Use case options

### API Configuration
Set your Groq API key via:
- Environment variable: `GROQ_API_KEY`
- Streamlit UI input field

## Future Enhancements

This architecture is designed to be extended with:
- Multiple use cases (Web Search Agent, Function Calling Agent, etc.)
- Tool integration (web search, database queries, etc.)
- Memory management (conversation history, semantic memory)
- Multi-turn conversations with context management
- Support for additional LLM providers

## License

This project is licensed under the terms specified in the LICENSE file.

---

**Built with** ❤️ for Agentic AI and LangGraph