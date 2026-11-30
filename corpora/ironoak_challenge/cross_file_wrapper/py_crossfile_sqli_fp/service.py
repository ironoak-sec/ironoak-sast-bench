from repo import run_customer_query

def lookup_customer(email: str):
    normalized = email.strip().lower()
    return run_customer_query(normalized)
