# Intelligent Customer Support Agent

An AI-powered customer support system built with LangChain and LangGraph that automatically categorizes, analyzes sentiment, and responds to customer queries using Google's Gemini model.

## Features

- **Automatic Query Categorization**: Classifies queries into Technical, Billing, or General categories
- **Sentiment Analysis**: Analyzes customer sentiment (Positive, Negative, Neutral)
- **Smart Routing**: Routes queries to appropriate handlers based on category and sentiment
- **Automatic Escalation**: Escalates negative sentiment queries to human agents
- **LangGraph Workflow**: Built with state-of-the-art graph-based workflow management
- **Powered by Google Gemini**: Uses Google's Gemini 2.5 Flash model for intelligent responses

## Project Structure

```
Intelligent-Customer-Support-Agent/
│
├── src/
│   ├── __init__.py          # Package initialization
│   ├── config.py            # Configuration and LLM initialization
│   ├── state.py             # State type definitions
│   ├── agent.py             # Agent node functions
│   └── workflow.py          # Main workflow builder
│
├── main.py                  # Main entry point with CLI
├── examples.py              # Example usage scripts
├── requirments.txt          # Python dependencies
├── .env.example             # Example environment configuration
├── README.md                # This file
└── temp.ipynb              # Original Jupyter notebook
```

## Installation

### Prerequisites

- Python 3.8 or higher
- Google API Key for Gemini models

### Steps

1. **Clone or download this repository**

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirments.txt
   ```

4. **Set up your environment variables**:
   - Copy `.env.example` to `.env`:
     ```bash
     copy .env.example .env  # Windows
     cp .env.example .env    # macOS/Linux
     ```
   - Edit `.env` and add your Google API key:
     ```
     GOOGLE_API_KEY=your_actual_api_key_here
     ```
   - Get your API key from: https://makersuite.google.com/app/apikey

## Usage

### Command Line Interface

#### Interactive Mode
Run the agent in interactive mode to chat continuously:
```bash
python main.py
```

#### Single Query
Process a single query:
```bash
python main.py --query "My internet is not working"
```

#### View Workflow Diagram
Display the Mermaid workflow diagram:
```bash
python main.py --diagram
```

#### Specify a Different Model
Use a different Gemini model:
```bash
python main.py --model gemini-1.5-pro
```

### Programmatic Usage

```python
from src.workflow import create_agent

# Initialize the agent
agent = create_agent()

# Process a query
result = agent.process_query("How do I reset my password?")

# Access the results
print(f"Category: {result['category']}")
print(f"Sentiment: {result['sentiment']}")
print(f"Response: {result['response']}")

# Visualize the workflow
agent.visualize_workflow()
```

### Example Scripts

Run the examples file to see the agent in action with predefined queries:
```bash
python examples.py
```

## Workflow

The agent follows this workflow:

```
┌─────────────┐
│   Start     │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Categorize  │  ← Classify query (Technical/Billing/General)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Sentiment  │  ← Analyze sentiment (Positive/Negative/Neutral)
└──────┬──────┘
       │
       ▼
    ┌──┴──────────────┐
    │                 │
    ▼                 ▼
Negative?         Positive/Neutral?
    │                 │
    ▼                 ▼
┌─────────┐     ┌──────────────┐
│Escalate │     │ Route by     │
│         │     │ Category     │
└─────────┘     └──────┬───────┘
                       │
         ┌─────────────┼─────────────┐
         │             │             │
         ▼             ▼             ▼
    ┌─────────┐  ┌─────────┐  ┌─────────┐
    │Technical│  │ Billing │  │ General │
    │ Handler │  │ Handler │  │ Handler │
    └─────────┘  └─────────┘  └─────────┘
         │             │             │
         └─────────────┴─────────────┘
                       │
                       ▼
                   ┌───────┐
                   │  END  │
                   └───────┘
```

## How It Works

1. **Categorization**: The query is first categorized into Technical, Billing, or General
2. **Sentiment Analysis**: The sentiment is analyzed (Positive, Negative, or Neutral)
3. **Routing Decision**: 
   - If sentiment is negative → Escalate to human agent
   - Otherwise → Route to appropriate handler based on category
4. **Response Generation**: The appropriate handler generates a contextual response
5. **Return Result**: The complete state with response is returned

## API Reference

### CustomerSupportAgent

Main class for the customer support agent.

**Constructor:**
```python
CustomerSupportAgent(api_key=None, model="gemini-2.5-flash")
```

**Methods:**
- `process_query(query: str) -> dict`: Process a customer query
- `get_mermaid_diagram() -> str`: Get the workflow diagram in Mermaid format
- `visualize_workflow()`: Print the workflow diagram

### AgentNodes

Collection of node functions for the workflow.

**Methods:**
- `categorize_query(state)`: Categorize the query
- `analyze_sentiment(state)`: Analyze sentiment
- `handle_technical_query(state)`: Handle technical queries
- `handle_billing_query(state)`: Handle billing queries
- `handle_general_query(state)`: Handle general queries
- `escalate(state)`: Escalate to human agent
- `route_query(state)`: Route based on sentiment and category

## Configuration

### Environment Variables

- `GOOGLE_API_KEY`: Your Google API key for accessing Gemini models (required)

### Model Configuration

You can specify different Gemini models when creating the agent:
```python
agent = create_agent(model="gemini-1.5-pro")
```

Available models:
- `gemini-2.5-flash` (default) - Fast and efficient
- `gemini-1.5-pro` - More capable for complex queries
- `gemini-1.5-flash` - Alternative flash model

## Examples

### Technical Query
```
Query: "My internet connection keeps dropping every few minutes"
Category: Technical
Sentiment: Neutral
Response: [Technical support response with troubleshooting steps]
```

### Billing Query
```
Query: "I was charged twice for my subscription"
Category: Billing
Sentiment: Neutral
Response: [Billing support response with next steps]
```

### Negative Sentiment (Escalation)
```
Query: "This is ridiculous! I've been waiting for 3 days!"
Category: General
Sentiment: Negative
Response: "This query has been escalated to a human agent due to its negative sentiment."
```

## Troubleshooting

### Environment Error
If you see `GOOGLE_API_KEY not found in .env`:
- Make sure you created a `.env` file
- Verify the file contains `GOOGLE_API_KEY=your_key`
- Check that the `.env` file is in the project root directory

### Import Errors
If you get import errors:
- Ensure all dependencies are installed: `pip install -r requirments.txt`
- Verify you're using Python 3.8 or higher
- Check that your virtual environment is activated

### API Errors
If you get API-related errors:
- Verify your API key is valid
- Check your internet connection
- Ensure you have quota/credits available on your Google Cloud account

## Development

### Running Tests
To test the agent with various queries:
```bash
python examples.py
```

### Extending the Agent

**Add a new category:**
1. Update the categorization prompt in `agent.py`
2. Add a new handler function in `AgentNodes` class
3. Update the routing logic in `route_query`
4. Add the new node to the workflow in `workflow.py`

**Customize responses:**
- Modify the prompts in the handler functions in `agent.py`
- Adjust the routing logic in `route_query` method

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

See [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [LangChain](https://langchain.com/)
- Powered by [Google Gemini](https://deepmind.google/technologies/gemini/)
- Workflow management by [LangGraph](https://langchain-ai.github.io/langgraph/)

## Support

For issues, questions, or suggestions, please open an issue in the repository.

---

**Note**: This is an AI-powered agent. While it provides intelligent responses, always review and validate responses for production use cases.