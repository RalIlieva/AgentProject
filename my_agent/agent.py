import requests
import math
import urllib.parse

HEADERS = {
    "User-Agent": "LocalAgent/1.0 ("
                  "https://github.com/RalIlieva/yourrepo"
                  ")"
}


def calculator_tool(expression: str) -> str:
    """
    Safely evaluate a math expression.
    """
    allowed_names = {
        k: v for k, v in math.__dict__.items() if not k.startswith("__")
    }
    try:
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return str(result)
    except Exception as e:
        return f"Error: {e}"


def wikipedia_tool(query: str) -> str:
    """
    Search Wikipedia using `action=query` and fetch summary.
    """
    try:
        search_url = "https://en.wikipedia.org/w/api.php"
        params = {
            "action": "query",
            "list": "search",
            "search": query,
            "format": "json",
            "limit": 1,
        }
        r = requests.get(search_url, params=params, headers=HEADERS, timeout=5)
        if r.status_code != 200:
            return f"Error: {r.status_code} during search."

        data = r.json()
        search_results = data.get("query", {}).get("search", [])
        if not search_results:
            return f"No Wikipedia results for '{query}'."

        title = search_results[0]["title"]
        url_title = urllib.parse.quote(title, safe="")
        summary_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/" \
                      f"{url_title}"

        s = requests.get(summary_url, headers=HEADERS, timeout=5)
        if s.status_code == 200:
            jd = s.json()
            return jd.get("extract", "No summary found.")
        return f"Error: {s.status_code} from Wikipedia."
    except Exception as e:
        return f"Error: {e}"


def agent(query: str) -> str:
    """
    Decide which tool to use.
    """
    math_symbols = set("0123456789+-*/().^")
    if any(ch in query for ch in math_symbols):
        return f"[Calculator] {calculator_tool(query)}"
    else:
        return f"[Wikipedia] {wikipedia_tool(query)}"
