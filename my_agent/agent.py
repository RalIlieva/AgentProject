import requests
import math


def calculator_tool(expression: str) -> str:
    """
    Safely evaluate a math expression.
    Supports +, -, *, /, **, sqrt, etc.
    """
    allowed_names = {
        k: v for k, v in math.__dict__.items() if not k.startswith("__")
    }

    try:
        result = eval(
            expression, {"__builtins__": {}},
            allowed_names
        )
        return str(result)
    except Exception as e:
        return f"Error: {e}"


def wikipedia_tool(query: str) -> str:
    """
    Fetch a summary from Wikipedia using REST API.
    """
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{query}"
    try:
        resp = requests.get(url, timeout=5)
        if resp.status_code == 200:
            data = resp.json()
            return data.get("extract", "No summary found.")
        return f"Error: {resp.status_code} from Wikipedia."
    except Exception as e:
        return f"Error: {e}"


def agent(query: str) -> str:
    """
    Simple decision-making agent:
    - If input looks like math, use calculator.
    - Otherwise, search Wikipedia.
    """
    math_symbols = set("0123456789+-*/().^")
    if any(ch in query for ch in math_symbols):
        return f"[Calculator] {calculator_tool(query)}"
    else:
        return f"[Wikipedia] {wikipedia_tool(query)}"
