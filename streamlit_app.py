import streamlit as st
import asyncio

from client import call_tool


st.title("Demo MCP Assistant")

a = st.number_input(
    "Enter first number",
    value=0
)

b = st.number_input(
    "Enter second number",
    value=0
)

operation = st.selectbox(
    "Choose operation",
    ["Add", "Multiply", "Divide", "Subtract", "Percentage"]
)


if st.button("Calculate"):

    tool_map = {
        "Add": "add",
        "Multiply": "mul",
        "Divide": "div",
        "Subtract": "sub",
        "Percentage": "percent"
    }

    tool_name = tool_map[operation]

    result = asyncio.run(
        call_tool(tool_name, a, b)
    )

    st.success(f"Result: {result}")
