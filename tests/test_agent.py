import my_agent.agent as ag


def test_calculator_add():
    assert ag.calculator_tool("2 + 2") == "4"


def test_calculator_sqrt():
    assert ag.calculator_tool("sqrt(16)") == "4.0"


def test_wiki_python():
    result = ag.wikipedia_tool("Python_(programming_language)")
    assert "Python" in result or "programming" in result
