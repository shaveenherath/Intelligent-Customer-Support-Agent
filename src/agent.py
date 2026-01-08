"""Node functions for the customer support agent workflow."""

from langchain_core.prompts import ChatPromptTemplate
from .state import State


class AgentNodes:
    """Collection of node functions for the customer support workflow."""
    
    def __init__(self, llm):
        """
        Initialize agent nodes with a language model.
        
        Args:
            llm: Language model instance for generating responses.
        """
        self.llm = llm
    
    def categorize_query(self, state: State) -> State:
        """
        Categorize the query into Technical, Billing, or General.
        
        Args:
            state: Current state containing the query.
        
        Returns:
            Updated state with category information.
        """
        prompt = ChatPromptTemplate.from_template(
            "Categorize the following customer query into one of these categories: "
            "Technical, Billing, General.\n\nQuery: {query}\nCategory:"
        )
        chain = prompt | self.llm
        category = chain.invoke({"query": state["query"]}).content.strip()
        new_state = dict(state)
        new_state['category'] = category
        return new_state
    
    def analyze_sentiment(self, state: State) -> State:
        """
        Analyze the sentiment of the customer query.
        
        Args:
            state: Current state containing the query.
        
        Returns:
            Updated state with sentiment information.
        """
        prompt = ChatPromptTemplate.from_template(
            "Analyze the sentiment of the following customer query. "
            "Respond with either 'Positive', 'Negative', or 'Neutral'.\n\n"
            "Query: {query}\nSentiment:"
        )
        chain = prompt | self.llm
        sentiment = chain.invoke({"query": state["query"]}).content.strip()
        new_state = dict(state)
        new_state['sentiment'] = sentiment
        return new_state
    
    def handle_technical_query(self, state: State) -> State:
        """
        Handle technical support queries.
        
        Args:
            state: Current state containing the query.
        
        Returns:
            Updated state with technical support response.
        """
        prompt = ChatPromptTemplate.from_template(
            "Provide a technical support response for the following customer query: "
            "{query}\nResponse:"
        )
        chain = prompt | self.llm
        response = chain.invoke({"query": state["query"]}).content.strip()
        new_state = dict(state)
        new_state['response'] = response
        return new_state
    
    def handle_billing_query(self, state: State) -> State:
        """
        Handle billing support queries.
        
        Args:
            state: Current state containing the query.
        
        Returns:
            Updated state with billing support response.
        """
        prompt = ChatPromptTemplate.from_template(
            "Provide a billing support response for the following customer query: "
            "{query}\nResponse:"
        )
        chain = prompt | self.llm
        response = chain.invoke({"query": state["query"]}).content.strip()
        new_state = dict(state)
        new_state['response'] = response
        return new_state
    
    def handle_general_query(self, state: State) -> State:
        """
        Handle general support queries.
        
        Args:
            state: Current state containing the query.
        
        Returns:
            Updated state with general support response.
        """
        prompt = ChatPromptTemplate.from_template(
            "Provide a general support response for the following customer query: "
            "{query}\nResponse:"
        )
        chain = prompt | self.llm
        response = chain.invoke({"query": state["query"]}).content.strip()
        new_state = dict(state)
        new_state['response'] = response
        return new_state
    
    def escalate(self, state: State) -> State:
        """
        Escalate the query to a human agent.
        
        Args:
            state: Current state.
        
        Returns:
            Updated state with escalation message.
        """
        new_state = dict(state)
        new_state['response'] = (
            "This query has been escalated to a human agent due to its negative sentiment."
        )
        return new_state
    
    @staticmethod
    def route_query(state: State) -> str:
        """
        Route the query based on sentiment and category.
        
        Args:
            state: Current state with sentiment and category.
        
        Returns:
            Name of the next node to execute.
        """
        sentiment = state.get('sentiment', '').lower()
        category = state.get('category', '').lower()
        
        if 'negative' in sentiment:
            return 'escalate'
        if 'technical' in category:
            return 'handle_technical_query'
        if 'billing' in category:
            return 'handle_billing_query'
        return 'handle_general_query'
