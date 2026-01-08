"""State definition for the customer support agent."""

from typing import TypedDict


class State(TypedDict):
    """State structure for the customer support workflow.
    
    Attributes:
        query: The customer's query/question.
        category: Categorization of the query (Technical, Billing, General).
        sentiment: Sentiment analysis result (Positive, Negative, Neutral).
        response: The generated response to the customer's query.
    """
    query: str
    category: str
    sentiment: str
    response: str
