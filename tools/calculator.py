from langchain_core.tools import tool

@tool
def calculator_tool(expression: str) -> str:
    """
    Use this tool to solve mathematical calculations.
    Example:
    25+45
    100/5
    12*15
    """
    try:
        result = eval(expression)
        return str(result)
    except Exception:
        return "Invalid mathematical expression."