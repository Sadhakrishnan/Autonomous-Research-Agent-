from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

class SummarizerAgent:
    def __init__(self, model="gpt-4o"):
        self.llm = ChatOpenAI(model=model)
        
        self.prompt = ChatPromptTemplate.from_template(
            "You are a Research Writer. Your goal is to write a detailed section of a research report based on the provided context.\n"
            "The section should be professional, well-structured, and include inline citations like [1], [2] referring to the sources.\n"
            "Subtopic: {subtopic}\n"
            "Context (Retrieved from sources):\n{context}\n"
            "Sources Mapping:\n{sources_mapping}\n\n"
            "Write the section in Markdown format."
        )

    def summarize(self, subtopic: str, context: str, sources_mapping: str):
        response = self.llm.invoke(self.prompt.format(
            subtopic=subtopic,
            context=context,
            sources_mapping=sources_mapping
        ))
        return response.content

if __name__ == "__main__":
    summarizer = SummarizerAgent()
    context = "AI is used in imaging to detect cancer. It can also help in drug discovery."
    sources_mapping = "[1] https://example.com/ai-imaging, [2] https://example.com/drug-discovery"
    print(summarizer.summarize("AI Applications", context, sources_mapping))
