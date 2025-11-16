# import pytest
import my_agent.agent as ag


# Calculator Tests
def test_calculator_add():
    """
    Check calculator's addition function.
    """
    assert ag.calculator_tool("2 + 2") == "4"


def test_calculator_sqrt():
    """
    Test calculator's square function.
    """
    assert ag.calculator_tool("sqrt(16)") == "4.0"


def test_calculator_power():
    """
    Test calculator's power function.
    """
    assert ag.calculator_tool("2 ** 3") == "8"


def test_calculator_invalid_expression():
    """
    Test that the calculator_tool correctly handles invalid math expressions.
    This test provides an incomplete expression ("2 +") - it should raise
    an error during evaluation. The function is expected to return a string
    containing the word "Error" instead of crashing or
    returning an incorrect result.
    """
    result = ag.calculator_tool("2 +")
    assert "Error" in result


def test_calculator_forbidden_code():
    """
    Test - the calculator_tool prevents execution of unsafe or malicious code.
    The test attempts to execute a dangerous expression that would normally
    invoke the operating system if Python's built-in functions were available.
    The calculator_tool should block such access and return an error message
    instead of executing the command.
    """
    result = ag.calculator_tool("__import__('os').system('ls')")
    assert "Error" in result


# Wikipedia Tests

def test_wikipedia_python():
    """
    Should return a real Wikipedia summary.
    """
    result = ag.wikipedia_tool("Python_(programming_language)")
    assert isinstance(result, str)
    assert any(
        keyword in result for keyword in ["Python", "programming", "language"]
    )


def test_wikipedia_invalid_page():
    """
    Should handle pages that do not exist.
    """
    result = ag.wikipedia_tool("ThisPageShouldNotExist123456789")
    assert "Error" in result or "No Wikipedia results" in result \
           or "No summary" in result


# Agent Integration Tests

def test_agent_calculator_branch():
    """
       Test that the agent correctly routes mathematical queries
       to the calculator tool.
       When the input query contains numeric or arithmetic symbols
       (e.g., "5 * 5"),
       the agent should detect it as a math expression, delegate it to the
       calculator_tool, and return a response prefixed with "[Calculator]".
       The response should also include the correct evaluated result.
    """
    response = ag.agent("5 * 5")
    assert response.startswith("[Calculator]")
    assert "25" in response


def test_agent_wikipedia_branch(monkeypatch):
    """
    Mock Wikipedia to isolate from network.
    """
    def fake_wiki(query):
        return "Mock summary for testing."

    monkeypatch.setattr(ag, "wikipedia_tool", fake_wiki)

    response = ag.agent("What is AI?")
    assert response.startswith("[Wikipedia]")
    assert "Mock summary" in response
