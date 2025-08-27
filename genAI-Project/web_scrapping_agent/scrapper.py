import os
from typing import Dict, Any
import streamlit as st
from dotenv import load_dotenv
from scrapegraphai.graphs import SmartScraperGraph

load_dotenv()

# Correct environment variable key
openai_api_key = os.getenv("OPENAI_APIKEY")


def run_scrapper(url: str, obj: str) -> Dict[str, any]:
    graph_config = {
        "llm": {
            "api_key": openai_api_key,
            "model": "openai/gpt-4o-mini"  # or "gpt-4o-mini" if that's correct for your version
        },
        "verbose": True,          # Optional: logs detailed info
        "headless": True          # Browser runs in background for scraping
    }
    smart_scraper_graph = SmartScraperGraph(
        prompt=prompt,
        source=url,
        config=graph_config
    )
    return smart_scraper_graph.run()


url = input("Enter URL:")
prompt = input("Enter Objectives:")
if url and prompt:
    result = run_scrapper(url, prompt)
    print(result)

    
