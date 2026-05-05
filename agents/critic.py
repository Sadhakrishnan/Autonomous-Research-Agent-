from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from typing import List
from dotenv import load_dotenv

load_dotenv()

class Critique(BaseModel):
    feedback: str = Field(description="Overall feedback on the report.")
    gaps: List[str] = Field(description="Missing topics or weak arguments.")
    suggested_improvements: List[str] = Field(description="Actionable steps to improve the report.")
    is_satisfactory: bool = Field(description="Whether the report meets quality standards.")

class CriticAgent:
    def __init__(self, model="gpt-4o"):
        self.llm = ChatOpenAI(model=model)
        self.parser = JsonOutputParser(pydantic_object=Critique)
        
        self.prompt = ChatPromptTemplate.from_template(
            "You are a Research Critic. Your goal is to analyze a research report and identify gaps, weak arguments, or missing citations.\n"
            "Report Draft:\n{draft}\n"
            "{format_instructions}"
        )

    def critique(self, draft: str):
        chain = self.prompt | self.llm | self.parser
        response = chain.invoke({
            "draft": draft,
            "format_instructions": self.parser.get_format_instructions()
        })
        return response

if __name__ == "__main__":
    critic = CriticAgent()
    draft = "# AI in Healthcare\nAI is great and it helps doctors."
    print(critic.critique(draft))
