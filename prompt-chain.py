# prompt-chain.py
import json

# === Category list ===
CATEGORIES = [
    "Account Opening", "Billing Issue", "Account Access",
    "Transaction Inquiry", "Card Services", "Account Statement",
    "Loan Inquiry", "General Information"
]

# === Required info per category ===
INFO_MAP = {
    "Account Opening": ["ID type", "preferred branch", "initial deposit"],
    "Billing Issue": ["invoice number", "billing cycle", "disputed amount"],
    "Account Access": ["username", "device", "error message"],
    "Transaction Inquiry": ["transaction ID", "date", "amount", "payee"],
    "Card Services": ["last 4 digits", "card type", "issue date", "merchant name"],
    "Account Statement": ["statement period", "delivery method"],
    "Loan Inquiry": ["loan type", "amount", "term"],
    "General Information": []
}

def run_prompt_chain(customer_message: str) -> list[dict]:
    """Run the 5-step prompt chain and return intermediate JSON results."""
    # --- Step 1: Intent ---
    step1 = {
        "intent_summary": f"Customer reports: {customer_message}",
        "tone": "urgent" if any(w in customer_message.lower() for w in ["now", "!", "freeze", "block"]) else "neutral",
        "requested_actions": ["block card"] if "card" in customer_message.lower() else []
    }

    # --- Step 2: Possible Categories ---
    keywords = {
        "Account Opening": ["open", "new account"],
        "Billing Issue": ["bill", "charge", "invoice"],
        "Account Access": ["login", "password", "locked"],
        "Transaction Inquiry": ["transaction", "payment", "transfer"],
        "Card Services": ["card", "freeze", "block", "lost"],
        "Account Statement": ["statement", "history"],
        "Loan Inquiry": ["loan", "credit"],
        "General Information": []
    }
    possible = []
    for cat in CATEGORIES:
        score = sum(1 for kw in keywords[cat] if kw in customer_message.lower())
        if score or cat == "General Information":
            possible.append({
                "category": cat,
                "confidence": "High" if score > 1 else "Medium" if score else "Low",
                "reason": f"Matched keywords: {keywords[cat]}"
            })
    step2 = {"possible_categories": possible[:3] or [{"category": "General Information", "confidence": "Low", "reason": "Fallback"}]}

    # --- Step 3: Select Best ---
    best = max(step2["possible_categories"], key=lambda x: ("High", "Medium", "Low").index(x["confidence"]))
    step3 = {
        "selected_category": best["category"],
        "selection_reason": f"Chosen due to {best['confidence']} confidence in '{best['category']}'."
    }

    # --- Step 4: Extract Details ---
    required = INFO_MAP.get(step3["selected_category"], [])
    provided = {}
    missing = []
    lower_msg = customer_message.lower()
    for field in required:
        if any(token in lower_msg for token in ["last 4", "date", "amount", "merchant", "type"]):
            provided[field] = "detected in message"
        else:
            missing.append(f"What is the {field.replace('_', ' ')}?")
    step4 = {"provided_info": provided, "missing_info": missing}

    # --- Step 5: Response ---
    ack = "I'm sorry to hear that — we’ll sort it out right away." if step1["tone"] == "urgent" else "Thank you for reaching out."
    questions = " " + " ".join([f"({i+1}) {q}" for i, q in enumerate(step4["missing_info"])]) if step4["missing_info"] else ""
    step5 = {
        "response": f"{ack} To resolve your {step3['selected_category'].lower()} request{questions}, we'll take action immediately."
    }

    return [step1, step2, step3, step4, step5]
