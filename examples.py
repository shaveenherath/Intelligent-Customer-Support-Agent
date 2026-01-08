"""Example usage of the Intelligent Customer Support Agent."""

from src.workflow import create_agent


def example_queries():
    """Run example queries through the customer support agent."""
    
    # Initialize the agent
    print("Initializing Customer Support Agent...")
    agent = create_agent()
    print("Agent initialized!\n")
    
    # Define example queries
    examples = [
        "My internet connection keeps dropping every few minutes. Can you help?",
        "I was charged twice for my subscription this month!",
        "What are your business hours?",
        "This is ridiculous! I've been waiting for 3 days and nobody helped me!",
        "How do I reset my password?",
        "Can you explain the charges on my latest bill?"
    ]
    
    # Process each example
    for i, query in enumerate(examples, 1):
        print(f"\n{'='*60}")
        print(f"Example {i}: {query}")
        print('='*60)
        
        result = agent.process_query(query)
        
        print(f"\nCategory:  {result['category']}")
        print(f"Sentiment: {result['sentiment']}")
        print(f"\nResponse:\n{result['response']}")
    
    # Show the workflow diagram
    print(f"\n\n{'='*60}")
    print("Workflow Diagram (Mermaid)")
    print('='*60)
    agent.visualize_workflow()


def custom_query_example():
    """Example of processing a custom query."""
    
    # Initialize the agent
    agent = create_agent()
    
    # Your custom query
    my_query = "How do I upgrade my plan?"
    
    print(f"Processing: {my_query}\n")
    result = agent.process_query(my_query)
    
    # Access individual components
    print(f"Category: {result['category']}")
    print(f"Sentiment: {result['sentiment']}")
    print(f"Response: {result['response']}")


def interactive_example():
    """Example of interactive mode."""
    
    agent = create_agent()
    
    print("Interactive Customer Support Agent")
    print("Type 'quit' to exit\n")
    
    while True:
        query = input("Enter your query: ").strip()
        
        if query.lower() in ['quit', 'exit']:
            break
        
        if not query:
            continue
        
        result = agent.process_query(query)
        print(f"\n{result['response']}\n")


if __name__ == "__main__":
    # Run the example queries
    example_queries()
    
    # Uncomment to try other examples:
    # custom_query_example()
    # interactive_example()
