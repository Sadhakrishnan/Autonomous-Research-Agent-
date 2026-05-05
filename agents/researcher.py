import sys
import os
# Add parent directory to path to import tools
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.search import search_web
from tools.scraper import scrape_url
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

class SearchResults(BaseModel):
    urls: List[str] = Field(description="A list of 3-5 relevant URLs found for the subtopic.")

class ResearcherAgent:
    def __init__(self, model="gpt-4o"):
        self.llm = ChatOpenAI(model=model)
        self.parser = JsonOutputParser(pydantic_object=SearchResults)
        
        self.prompt = ChatPromptTemplate.from_template(
            "You are a Research Assistant. Given a subtopic, identify the most relevant URLs from the search results provided.\n"
            "Subtopic: {subtopic}\n"
            "Search Results Snippets:\n{snippets}\n"
            "{format_instructions}"
        )

    def research(self, subtopic: str):
        # 1. Search web
        print(f"Searching for: {subtopic}")
        snippets = search_web(subtopic)
        
        # 2. Extract URLs from snippets (using LLM to filter)
        chain = self.prompt | self.llm | self.parser
        response = chain.invoke({
            "subtopic": subtopic,
            "snippets": snippets,
            "format_instructions": self.parser.get_format_instructions()
        })
        
        urls = response["urls"]
        
        # 3. Scrape each URL
        research_data = []
        for url in urls:
            print(f"Scraping: {url}")
            content = scrape_url(url)
            if not content.startswith("Error"):
                research_data.append({
                    "url": url,
                    "content": content,
                    "subtopic": subtopic
                })
        
        return research_data

if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        print("OPENAI_API_KEY not found.")
    else:
        researcher = ResearcherAgent()
        data = researcher.research("AI in healthcare diagnostics")
        for d in data:
            print(f"Source: {d['url']} (Length: {len(d['content'])})")
