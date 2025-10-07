import math
from mcp.server.fastmcp import FastMCP


# Create an MCP server
mcp = FastMCP(
    name="Math Server",
    host="0.0.0.0",  # only used for SSE transport (localhost)
    port=8000,  # only used for SSE transport (set this to any port)
    stateless_http=True,
)

@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers together"""
    return a + b


@mcp.tool()
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers together"""
    return a * b

@mcp.tool()
def subtract_numbers(a: float, b: float) -> float:
    """Subtract second number from first"""
    return a - b


@mcp.tool()
def divide_numbers(a: float, b: float) -> float:
    """Divide first number by second"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    
    return a / b


@mcp.resource("constant://pi")
def get_pi() -> str:
    """
    Mathematical constant π (pi) - ratio of circle's circumference to diameter.
    """
    return math.pi


@mcp.resource("constant://e")
def get_e() -> str:
    """
    Mathematical constant e (Euler's number) - base of natural logarithm.
    """
    return math.e


@mcp.prompt()
def solve_problem(problem: str) -> str:
    """
    Template for solving mathematical problems step by step.
    
    Args:
        problem: The problem to solve
    """
    return f"""You are a mathematics tutor helping a student solve a problem. 
Use the available math tools to perform calculations.

Problem: {problem}

Please solve this problem following these steps:

1. **Understand the Problem**
   - Identify what is being asked
   - List the given information
   - Determine what needs to be found

2. **Plan the Solution**
   - Identify which mathematical concepts apply
   - Determine which tools or formulas are needed
   - Outline the steps required

3. **Execute the Plan**
   - Perform calculations step by step
   - Use appropriate math tools for each operation
   - Show your work clearly

4. **Verify the Answer**
   - Check if the answer makes sense
   - Verify calculations
   - State the final answer with appropriate units

5. **Reflect**
   - Explain the key concepts used
   - Mention any alternative approaches

Remember to:
- Use the available math tools (add, multiply, divide, etc.) and resources
- Show all steps clearly
- Explain your reasoning
- Include units where applicable
"""


# Run the server
if __name__ == "__main__":
    mcp.run(transport="streamable-http")