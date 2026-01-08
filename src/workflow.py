"""Main workflow builder for the Intelligent Customer Support Agent."""

from langgraph.graph import StateGraph, END
from .state import State
from .agent import AgentNodes
from .config import initialize_llm


class CustomerSupportAgent:
    """Main customer support agent class that builds and manages the workflow."""
    
    def __init__(self, api_key: str = None, model: str = "gemini-2.5-flash"):
        """
        Initialize the customer support agent.
        
        Args:
            api_key: Google API key. If None, will load from environment.
            model: Model name to use. Default is "gemini-2.5-flash".
        """
        self.llm = initialize_llm(api_key, model)
        self.nodes = AgentNodes(self.llm)
        self.app = self._build_workflow()
    
    def _build_workflow(self):
        """
        Build the LangGraph workflow for customer support.
        
        Returns:
            Compiled workflow application.
        """
        workflow = StateGraph(State)
        
        # Add nodes
        workflow.add_node('categorize', self.nodes.categorize_query)
        workflow.add_node('sentiment', self.nodes.analyze_sentiment)
        workflow.add_node('handle_technical_query', self.nodes.handle_technical_query)
        workflow.add_node('handle_billing_query', self.nodes.handle_billing_query)
        workflow.add_node('handle_general_query', self.nodes.handle_general_query)
        workflow.add_node('escalate', self.nodes.escalate)
        
        # Add edges
        workflow.add_edge('categorize', 'sentiment')
        
        # Conditional routing based on sentiment and category
        workflow.add_conditional_edges(
            'sentiment',
            self.nodes.route_query,
            {
                'handle_technical_query': 'handle_technical_query',
                'handle_billing_query': 'handle_billing_query',
                'handle_general_query': 'handle_general_query',
                'escalate': 'escalate'
            }
        )
        
        # Terminal edges
        workflow.add_edge('handle_technical_query', END)
        workflow.add_edge('handle_billing_query', END)
        workflow.add_edge('handle_general_query', END)
        workflow.add_edge('escalate', END)
        
        # Set entry point
        workflow.set_entry_point('categorize')
        
        # Compile and return
        return workflow.compile()
    
    def process_query(self, query: str) -> dict:
        """
        Process a customer query through the support workflow.
        
        Args:
            query: The customer's query/question.
        
        Returns:
            Dictionary containing the complete state with response.
        """
        initial_state = {
            "query": query,
            "category": "",
            "sentiment": "",
            "response": ""
        }
        
        result = self.app.invoke(initial_state)
        return result
    
    def get_mermaid_diagram(self) -> str:
        """
        Generate a Mermaid diagram of the workflow.
        
        Returns:
            Mermaid diagram code as a string.
        """
        graph = self.app.get_graph()
        return graph.draw_mermaid()
    
    def visualize_workflow(self):
        """Print the Mermaid diagram of the workflow."""
        print(self.get_mermaid_diagram())


def create_agent(api_key: str = None, model: str = "gemini-2.5-flash") -> CustomerSupportAgent:
    """
    Factory function to create a customer support agent.
    
    Args:
        api_key: Google API key. If None, will load from environment.
        model: Model name to use. Default is "gemini-2.5-flash".
    
    Returns:
        Initialized CustomerSupportAgent instance.
    """
    return CustomerSupportAgent(api_key, model)
