import requests
import math
import urllib.parse

HEADERS = {
    "User-Agent": "LocalAgent/1.0 (https://github.com/RalIlieva/yourrepo)"
}


def calculator_tool(expression: str) -> str:
    """
    Safely evaluate a math expression.
    """
    allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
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
            "srsearch": query,
            "format": "json",
            "srlimit": 1,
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
        summary_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{url_title}"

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


# # Improved version - not working wiki search
#
# import ast
# import math
# import operator as op
# import requests
# import urllib.parse
#
#
# # ---------- Safe Calculator ----------
# BINARY_OPS = {
#     ast.Add: op.add,
#     ast.Sub: op.sub,
#     ast.Mult: op.mul,
#     ast.Div: op.truediv,
#     ast.FloorDiv: op.floordiv,
#     ast.Mod: op.mod,
#     ast.Pow: op.pow,
# }
#
# UNARY_OPS = {
#     ast.UAdd: lambda x: +x,
#     ast.USub: lambda x: -x,
# }
#
# ALLOWED_FUNCS = {
#     "sqrt": math.sqrt,
#     "sin": math.sin,
#     "cos": math.cos,
#     "tan": math.tan,
#     "log": math.log,
#     "log10": math.log10,
#     "exp": math.exp,
#     "pow": math.pow,
#     "abs": abs,
#     "round": round,
#     "floor": math.floor,
#     "ceil": math.ceil,
# }
#
#
# def _eval_node(node: ast.AST) -> float:
#     """Recursively evaluate an AST node with only safe ops/functions."""
#     if isinstance(node, ast.Expression):
#         return _eval_node(node.body)
#
#     if isinstance(node, ast.Constant):
#         if isinstance(node.value, (int, float)):
#             return node.value
#         raise ValueError("Only numeric constants allowed.")
#
#     if isinstance(node, ast.BinOp):
#         left = _eval_node(node.left)
#         right = _eval_node(node.right)
#         op_type = type(node.op)
#         if op_type in BINARY_OPS:
#             return BINARY_OPS[op_type](left, right)
#         raise ValueError(f"Operator {op_type} not allowed.")
#
#     if isinstance(node, ast.UnaryOp):
#         operand = _eval_node(node.operand)
#         op_type = type(node.op)
#         if op_type in UNARY_OPS:
#             return UNARY_OPS[op_type](operand)
#         raise ValueError(f"Unary operator {op_type} not allowed.")
#
#     if isinstance(node, ast.Call):
#         if isinstance(node.func, ast.Name):
#             fname = node.func.id
#             if fname not in ALLOWED_FUNCS:
#                 raise ValueError(f"Function '{fname}' not allowed.")
#             args = [_eval_node(a) for a in node.args]
#             return ALLOWED_FUNCS[fname](*args)
#         raise ValueError("Only direct function calls allowed.")
#
#     raise ValueError(f"Unsupported expression element: {type(node).__name__}")
#
#
# def calculator_tool(expression: str) -> str:
#     """Safely evaluate a math expression."""
#     try:
#         expr = expression.replace("^", "**")
#         node = ast.parse(expr, mode="eval")
#         result = _eval_node(node)
#         return str(result)
#     except Exception as e:
#         return f"Error: {e}"
#
#
# # ---------- Wikipedia ----------
# HEADERS = {
#     "User-Agent": "LocalAgent/1.0 (https://github.com/RalIlieva/AgentProject)"
# }
#
#
# def wikipedia_tool(query: str) -> str:
#     """Search Wikipedia first, then fetch a summary."""
#     try:
#         search_url = "https://en.wikipedia.org/w/api.php"
#         params = {
#             "action": "opensearch",
#             "search": query,
#             "limit": 1,
#             "namespace": 0,
#             "format": "json",
#         }
#         resp = requests.get(search_url, params=params, headers=HEADERS, timeout=5)
#         if resp.status_code != 200:
#             return f"Error: {resp.status_code} during search."
#
#         data = resp.json()
#         titles = data[1]
#         if not titles:
#             return f"No Wikipedia results for '{query}'."
#
#         title = titles[0]
#         url_title = urllib.parse.quote(title, safe="")
#         summary_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{url_title}"
#
#         s = requests.get(summary_url, headers=HEADERS, timeout=5)
#         if s.status_code == 200:
#             jd = s.json()
#             return jd.get("extract", "No summary found.")
#         return f"Error: {s.status_code} from Wikipedia."
#     except Exception as e:
#         return f"Error: {e}"
#
#
# # ---------- Simple Agent ----------
# def agent(query: str) -> str:
#     """Route queries to calculator or Wikipedia."""
#     math_symbols = set("0123456789+-*/().^")
#     if any(ch in query for ch in math_symbols):
#         return f"[Calculator] {calculator_tool(query)}"
#     else:
#         return f"[Wikipedia] {wikipedia_tool(query)}"
#
#
# if __name__ == "__main__":
#     print("🤖 Local Agent Ready! Type 'quit' to exit.")
#     while True:
#         q = input("Ask me anything: ")
#         if q.lower() in ["quit", "exit"]:
#             break
#         print(agent(q))


# Initial version
# import requests
# import math
#
#
# def calculator_tool(expression: str) -> str:
#     """
#     Safely evaluate a math expression.
#     Supports +, -, *, /, **, sqrt, etc.
#     """
#     allowed_names = {
#         k: v for k, v in math.__dict__.items() if not k.startswith("__")
#     }
#
#     try:
#         result = eval(
#             expression, {"__builtins__": {}},
#             allowed_names
#         )
#         return str(result)
#     except Exception as e:
#         return f"Error: {e}"
#
#
# def wikipedia_tool(query: str) -> str:
#     """
#     Fetch a summary from Wikipedia using REST API.
#     """
#     url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{query}"
#     try:
#         resp = requests.get(url, timeout=5)
#         if resp.status_code == 200:
#             data = resp.json()
#             return data.get("extract", "No summary found.")
#         return f"Error: {resp.status_code} from Wikipedia."
#     except Exception as e:
#         return f"Error: {e}"
#
#
# def agent(query: str) -> str:
#     """
#     Simple decision-making agent:
#     - If input looks like math, use calculator.
#     - Otherwise, search Wikipedia.
#     """
#     math_symbols = set("0123456789+-*/().^")
#     if any(ch in query for ch in math_symbols):
#         return f"[Calculator] {calculator_tool(query)}"
#     else:
#         return f"[Wikipedia] {wikipedia_tool(query)}"
