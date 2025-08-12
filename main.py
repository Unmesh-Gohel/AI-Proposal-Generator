import os
import sys
from crewai import Crew, Process
from agents import ProposalAgents
from tasks import ProposalTasks
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv()

# --- Robust API Key Check ---
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("ERROR: OPENAI_API_KEY not found.")
    print("Please make sure you have a .env file in the correct location with the OPENAI_API_KEY.")
    print("The .env file should be in the same directory as this script.")
    sys.exit(1)

# Define the LLM
llm = ChatOpenAI(
    model="gpt-4",
    temperature=0.7,
)

class ProposalCrew:
    def __init__(self):
        self.agents = ProposalAgents(llm=llm)
        self.tasks = ProposalTasks()

    def run(self, job_description, user_skills, portfolio_url):
        # Instantiate Agents
        job_reader_agent = self.agents.job_reader_agent()
        skill_mapper_agent = self.agents.skill_mapper_agent()
        proposal_writer_agent = self.agents.proposal_writer_agent()
        confidence_coach_agent = self.agents.confidence_coach_agent()
        review_agent = self.agents.review_agent()

        # Instantiate Tasks with correct context and inputs
        analyze_job_task = self.tasks.analyze_job_description(
            job_reader_agent, job_description
        )
        map_skills_task = self.tasks.map_skills(
            skill_mapper_agent, user_skills, context=analyze_job_task
        )
        write_proposal_task = self.tasks.write_proposal(
            proposal_writer_agent, context=map_skills_task, portfolio_url=portfolio_url
        )
        coach_confidence_task = self.tasks.coach_confidence(
            confidence_coach_agent, context=write_proposal_task
        )
        review_and_edit_task = self.tasks.review_and_edit(
            review_agent, context=coach_confidence_task
        )

        # Form the Crew
        crew = Crew(
            agents=[
                job_reader_agent,
                skill_mapper_agent,
                proposal_writer_agent,
                confidence_coach_agent,
                review_agent,
            ],
            tasks=[
                analyze_job_task,
                map_skills_task,
                write_proposal_task,
                coach_confidence_task,
                review_and_edit_task,
            ],
            process=Process.sequential,
            verbose=True,
        )

        result = crew.kickoff()
        return result

if __name__ == "__main__":
    print("## Welcome to the AI Proposal Generator (CLI Mode) ##")
    print("-----------------------------------------------------")

    # Example data for running in CLI mode
    job_description = """
    We are looking for a freelance Data Entry Specialist to help us with a short-term project.
    The ideal candidate will be responsible for accurately inputting customer data from various sources into our CRM system.
    You must have a high attention to detail and be able to work independently.
    No prior experience in our specific CRM is required, as training will be provided.
    We need someone who is reliable and can meet deadlines.
    """
    user_skills = """
    - Excellent communication skills from my time as a retail sales associate.
    - Proficient in Microsoft Excel and Google Sheets.
    - Strong organizational skills, developed while managing inventory.
    - Quick learner, adapted to a new POS system in less than a week.
    - Detail-oriented, responsible for handling cash transactions accurately.
    """
    portfolio_url = "https://github.com/your-username/your-repo"

    proposal_crew = ProposalCrew()
    final_proposal = proposal_crew.run(job_description, user_skills, portfolio_url)

    print("\n\n## Final Proposal ##")
    print("--------------------")
    print(final_proposal)
