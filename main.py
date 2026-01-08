"""Main entry point for the Intelligent Customer Support Agent."""

import argparse
from src.workflow import create_agent


def main():
    """Main function to run the customer support agent."""
    parser = argparse.ArgumentParser(
        description='Intelligent Customer Support Agent',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python main.py
  
  # Process a single query
  python main.py --query "My internet is not working"
  
  # Show workflow diagram
  python main.py --diagram
        """
    )
    
    parser.add_argument(
        '--query',
        type=str,
        help='Customer query to process'
    )
    
    parser.add_argument(
        '--diagram',
        action='store_true',
        help='Display the workflow diagram'
    )
    
    parser.add_argument(
        '--model',
        type=str,
        default='gemini-2.5-flash',
        help='Model name to use (default: gemini-2.5-flash)'
    )
    
    args = parser.parse_args()
    
    try:
        # Create the agent
        print("Initializing Customer Support Agent...")
        agent = create_agent(model=args.model)
        print("Agent initialized successfully!\n")
        
        # Show diagram if requested
        if args.diagram:
            print("Workflow Diagram (Mermaid):")
            print("=" * 50)
            agent.visualize_workflow()
            print("=" * 50)
            return
        
        # Process single query if provided
        if args.query:
            print(f"Processing query: {args.query}\n")
            result = agent.process_query(args.query)
            print_result(result)
            return
        
        # Interactive mode
        print("Interactive Mode - Enter 'quit' or 'exit' to stop")
        print("=" * 50)
        
        while True:
            query = input("\nEnter customer query: ").strip()
            
            if query.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            
            if not query:
                print("Please enter a valid query.")
                continue
            
            print("\nProcessing...")
            result = agent.process_query(query)
            print_result(result)
    
    except EnvironmentError as e:
        print(f"Configuration Error: {e}")
        print("\nMake sure you have created a .env file with your GOOGLE_API_KEY")
        return 1
    
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Goodbye!")
        return 0
    
    except Exception as e:
        print(f"Error: {e}")
        return 1
    
    return 0


def print_result(result: dict):
    """
    Print the result in a formatted way.
    
    Args:
        result: Result dictionary from the agent.
    """
    print("\n" + "=" * 50)
    print("RESULT")
    print("=" * 50)
    print(f"Category:  {result.get('category', 'N/A')}")
    print(f"Sentiment: {result.get('sentiment', 'N/A')}")
    print(f"\nResponse:\n{result.get('response', 'N/A')}")
    print("=" * 50)


if __name__ == "__main__":
    exit(main())
