def recommend_department(category: str) -> str:
    """Map a complaint category to a simple support department."""
    key = str(category or "").strip().lower()

    mapping = {
        "credit reporting": "Credit & Reporting Support",
        "credit report": "Credit & Reporting Support",
        "debt collection": "Debt Resolution Team",
        "mortgage": "Mortgage Support",
        "billing / payment": "Billing & Payments",
        "billing": "Billing & Payments",
        "payment": "Billing & Payments",
        "refund": "Billing & Payments",
        "technical support": "Technical Support",
        "tech support": "Technical Support",
        "delivery": "Delivery & Shipping",
        "shipping": "Delivery & Shipping",
        "account support": "Account Support",
        "account": "Account Support",
        "security": "Account Support",
        "product support": "Product Support",
        "product": "Product Support",
        "service": "Technical Support",
    }

    for pattern, department in mapping.items():
        if pattern in key:
            return department

    for candidate in [
        "billing",
        "refund",
        "charge",
        "payment",
        "tech",
        "login",
        "account",
        "delivery",
        "shipping",
        "product",
    ]:
        if candidate in key:
            return mapping.get(candidate, "Other")

    return "Other"
