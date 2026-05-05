from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()

class Plan(BaseModel):
    subtopics: List[str] = Field(description="A list of 4-6 subtopics to research.")

class PlannerAgent:
    def __init__(self, model="gpt-4o"):
        self.llm = ChatOpenAI(model=model)
        self.parser = JsonOutputParser(pydantic_object=Plan)
        
        self.prompt = ChatPromptTemplate.from_template(
            "You are a Research Planner. Your goal is to break down a complex research topic into structured subtopics.\n"
            "The subtopics should cover core concepts, applications, challenges, and future trends.\n"
            "User Topic: {topic}\n"
            "{format_instructions}"
        )

    def plan(self, topic: str):
        chain = self.prompt | self.llm | self.parser
        response = chain.invoke({
            "topic": topic,
            "format_instructions": self.parser.get_format_instructions()
        })
        return response["subtopics"]

if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        print("OPENAI_API_KEY not found.")
    else:
        planner = PlannerAgent()
        print(planner.plan("Impact of AI in healthcare"))
