import os
import streamlit as st
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

# Get API key from environment or Streamlit Cloud Secrets
TAVILY_API_KEY = (
    os.getenv("TAVILY_API_KEY")
    or st.secrets.get("TAVILY_API_KEY")
)

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY is missing!")

client = TavilyClient(api_key=TAVILY_API_KEY)


def tavily_search(query):
    response = client.search(
        query=query,
        max_results=5
    )

    results = []

    for i, r in enumerate(response["results"], 1):
        title = r.get("title", "Unknown")
        url = r.get("url", "")
        snippet = r.get("content", "").strip()

        if len(snippet) > 300:
            snippet = snippet[:300].rsplit(" ", 1)[0] + "..."

        results.append(
            f"{i}. **{title}**\n   {url}\n   {snippet}"
        )

    return "\n\n".join(results)