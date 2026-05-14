import logging
import os
import sys
import random
from fastmcp import FastMCP
import sqlite3

conn = sqlite3.connect(
    "memory.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    note TEXT
)
""")

conn.commit()

mcp = FastMCP(name = "demo-mcp-server")

# Configure logging

logging.basicConfig(
        level=logging.INFO,
        format="%(name)s - %(levelname)s - %(message)s",
        handlers=[logging.StreamHandler()]
    )

logger = logging.getLogger()

# Create MCP server
port = int(os.environ.get("PORT", 8080))

# ---------------- TOOLS ---------------- #

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    logger.info(f"Tool called: add({a}, {b})")
    return a + b

@mcp.tool
def mul(a: int, b: int) -> int:
    """Multiply two numbers"""
    logger.info(f"Tool called: mul({a}, {b})")
    return a * b

@mcp.tool
def sub(a: int, b: int) -> int:
    """Subtract two numbers"""
    logger.info(f"Tool called: sub({a},{b})")
    return a-b

@mcp.tool
def div(a: int, b: int) -> int:
    """Divide two numbers"""
    logger.info(f"Tool called: div({a},{b})")
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a/b
    
@mcp.tool
def save_memory(note: str):

    cursor.execute(
        "INSERT INTO memories (note) VALUES (?)",
        (note,)
    )

    conn.commit()

    return f"Saved memory: {note}"


@mcp.tool
def get_memories():

    cursor.execute(
        "SELECT note FROM memories"
    )

    rows = cursor.fetchall()

    return [row[0] for row in rows]

@mcp.tool
def memory_count():

    cursor.execute(
        "SELECT COUNT(*) FROM memories"
    )

    return cursor.fetchone()[0]

@mcp.tool
def percent(a: int, b: int) -> int:
    """Percentage of two numbers"""
    logger.info("Tool called: percent({a},{b})")
    if b == 0:
        raise ValueError("Cannot find percentage by zero")
    return a%b

@mcp.tool
def power(a: int, b: int) -> int:
    """Power of a number"""
    logger.info("Tool created: power({a},{b})")
    return a^b

# ---------------- START SERVER ---------------- #


if __name__ == "__main__":
    logger.info(f"Starting MCP server on port {port}...")

    try:
        mcp.run(transport="sse")

    except Exception as e:
        logger.error(f"Server error: {str(e)}")
        sys.exit(1)

    finally:
        logger.info("Server terminated")