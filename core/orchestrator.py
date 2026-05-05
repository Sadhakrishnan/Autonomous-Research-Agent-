import sys
import os
# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.planner import PlannerAgent
from agents.researcher import ResearcherAgent
from agents.summarizer import SummarizerAgent
from agents.critic import CriticAgent
from memory.vector_store import VectorStoreManager
from dotenv import load_dotenv

load_dotenv()

class ResearchOrchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.researcher = ResearcherAgent()
        self.summarizer = SummarizerAgent()
        self.critic = CriticAgent()
        self.memory = VectorStoreManager()
        self.sources = []

    def run(self, topic: str, iterations: int = 2):
        print(f"Starting research on: {topic}")
        
        # 1. Planning
        subtopics = self.planner.plan(topic)
        print(f"Generated subtopics: {subtopics}")
        
        full_report = f"# Research Report: {topic}\n\n"
        
        # 2. Research & Summarize Loop
        for subtopic in subtopics:
            print(f"\n--- Researching Subtopic: {subtopic} ---")
            data = self.researcher.research(subtopic)
            
            texts = [d['content'] for d in data]
            metadatas = [{"url": d['url'], "subtopic": subtopic} for d in data]
            
            if texts:
                self.memory.add_texts(texts, metadatas=metadatas)
                self.sources.extend([d['url'] for d in data if d['url'] not in self.sources])
            
            context = self.memory.get_context(subtopic)
            
            # Create sources mapping for citations
            sources_mapping = "\n".join([f"[{i+1}] {url}" for i, url in enumerate(self.sources)])
            
            section = self.summarizer.summarize(subtopic, context, sources_mapping)
            full_report += f"\n{section}\n"

        # 3. Refinement Loop
        for i in range(iterations):
            print(f"\n--- Refinement Iteration {i+1} ---")
            critique = self.critic.critique(full_report)
            print(f"Critique: {critique['feedback']}")
            
            if critique['is_satisfactory'] and i > 0:
                print("Report is satisfactory. Ending refinement.")
                break
                
            # Use gaps to do more research if needed
            for gap in critique['gaps']:
                print(f"Addressing gap: {gap}")
                gap_data = self.researcher.research(gap)
                if gap_data:
                    self.memory.add_texts([d['content'] for d in gap_data], [{"url": d['url'], "gap": gap} for d in gap_data])
                    self.sources.extend([d['url'] for d in gap_data if d['url'] not in self.sources])

            # Regenerate full report or specific sections (simplified here as full regeneration)
            context = self.memory.get_context(topic, k=10)
            sources_mapping = "\n".join([f"[{i+1}] {url}" for i, url in enumerate(self.sources)])
            full_report = self.summarizer.summarize(f"Full Report: {topic}", context, sources_mapping)

        # Append references
        full_report += "\n\n## References\n"
        for i, url in enumerate(self.sources):
            full_report += f"{i+1}. {url}\n"
            
        return full_report

if __name__ == "__main__":
    orchestrator = ResearchOrchestrator()
    report = orchestrator.run("Small Language Models vs Large Language Models", iterations=1)
    with open("report.md", "w", encoding="utf-8") as f:
        f.write(report)
    print("Report generated: report.md")
