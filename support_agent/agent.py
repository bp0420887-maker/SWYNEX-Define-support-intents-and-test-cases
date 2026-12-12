
from google.adk.agents.llm_agent import Agent

def check_support_request(question: str) -> dict:
    """Classifies a support question and returns only an approved response."""

    text = question.lower().strip()

    if not text:
        return {
            "intent": "unknown request",
            "action": "abstain",
            "answer": "No verified answer is available."
        }

    if any(word in text for word in ["invoice", "billing", "bill"]):
        return {
            "intent": "billing question",
            "action": "route to support",
            "answer": "Contact billing support for invoice review."
        }

    if any(word in text for word in ["password", "reset access", "forgot password"]):
        return {
            "intent": "password reset",
            "action": "answer",
            "answer": "Use account settings to request a reset."
        }

    return {
        "intent": "unknown request",
        "action": "abstain",
        "answer": "No verified answer is available."
    }

root_agent = Agent(
    model="gemini-3.8-flash",
    name="support_agent",
    description="A customer support knowledge assistant.",
    instruction=(
        "You are a support knowledge assistant. "
        "Always use the check_support_request tool for customer questions. "
        "Return the tool's approved answer without adding general advice. "
        "Never invent answers or disclose private user records."
    ),
    tools=[check_support_request],
)