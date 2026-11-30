"""Transparent, rule-based workflow helpers for the demo dashboard."""

CATEGORY_KEYWORDS = {
    "Billing & Payments": ["charged", "payment", "billing", "refund", "invoice", "subscription"],
    "Technical Support": ["crash", "error", "bug", "upload", "login", "not working", "issue"],
    "Account & Access": ["email", "password", "account", "profile", "verification", "sign in"],
    "Order & Delivery": ["order", "delivery", "shipped", "tracking", "received"],
}
POSITIVE = {"thank", "thanks", "great", "good", "excellent", "happy", "solved", "quickly"}
NEGATIVE = {"angry", "annoying", "frustrating", "frustrated", "urgent", "never", "delay", "crash", "nobody", "charged twice"}

def classify_message(message: str) -> str:
    text = str(message).lower()
    scores = {category: sum(word in text for word in words) for category, words in CATEGORY_KEYWORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] else "General Enquiry"

def estimate_sentiment(message: str) -> str:
    text = str(message).lower()
    positive = sum(word in text for word in POSITIVE)
    negative = sum(word in text for word in NEGATIVE)
    if negative > positive:
        return "Negative"
    if positive > negative:
        return "Positive"
    return "Neutral"

def suggest_priority(message: str, sentiment: str) -> str:
    text = str(message).lower()
    if any(term in text for term in ["urgent", "charged twice", "cannot access", "can't access", "nobody has responded"]):
        return "High"
    if sentiment == "Negative":
        return "Medium"
    return "Low"

def review_reply(reply: str) -> dict:
    text = str(reply).strip()
    lower = text.lower()
    checks = {
        "Acknowledges customer": any(term in lower for term in ["sorry", "understand", "thank", "glad"]),
        "Provides an action or next step": any(term in lower for term in ["will ", "please ", "go to", "select ", "open ", "check", "update"]),
        "Sets an expectation": any(term in lower for term in ["today", "tomorrow", "within", "business day", "by "]),
        "Professional length": 12 <= len(text.split()) <= 90,
    }
    score = round(sum(checks.values()) / len(checks) * 100)
    return {"quality_score": score, **checks}

def recommend_action(category: str, sentiment: str, priority: str) -> str:
    if priority == "High":
        return "Escalate promptly and provide a clear update time."
    if sentiment == "Negative":
        return "Acknowledge the concern, investigate the cause, and follow up."
    if category == "Technical Support":
        return "Collect device/app details and share troubleshooting steps."
    if category == "Billing & Payments":
        return "Verify the transaction and explain the billing or refund process."
    return "Answer clearly and confirm whether the customer needs anything else."
