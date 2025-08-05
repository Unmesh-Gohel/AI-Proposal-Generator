from crewai import Task
from utils import PROPOSAL_TEMPLATE

class ProposalTasks:
    def analyze_job_description(self, agent, job_description):
        return Task(
            description=f"Analyze the following job description and extract key information.\n\n"
                        f"Job Description:\n---\n{job_description}\n---\n\n"
                        f"Focus on identifying the required skills, technologies, client needs, and project goals. "
                        f"Provide a concise summary of the most critical aspects.",
            expected_output="A summarized list of key requirements, skills, and project goals.",
            agent=agent,
        )

    def map_skills(self, agent, user_skills, context):
        return Task(
            description=f"Take the user's skills and map them to the extracted job requirements. "
                        f"User's skills are: {user_skills}.\n\n"
                        f"Identify which of the user's skills are transferable to the job's needs. "
                        f"Explain how each skill is relevant, even if it's not a direct match.",
            expected_output="A list of 2-3 of the user's skills mapped to the job requirements, with brief explanations of their relevance.",
            agent=agent,
            context=[context],
        )

    def write_proposal(self, agent, context):
        return Task(
            description="Using the mapped skills and the job analysis, write a persuasive and professional proposal. "
                        f"Use the following template to structure the proposal:\n\n"
                        f"PROPOSAL TEMPLATE:\n---\n{PROPOSAL_TEMPLATE}\n---\n\n"
                        f"Fill in the template with the user's mapped skills, making sure to sound confident and competent. "
                        f"Do not make up experience you don't have. Be honest but frame the skills positively.",
            expected_output="A complete, well-written proposal draft under 250 words.",
            agent=agent,
            context=[context],
        )

    def coach_confidence(self, agent, context):
        return Task(
            description="Review the generated proposal draft for tone and confidence. "
                        "Rewrite any sentences that sound apologetic, insecure, or weak. "
                        "The goal is to sound professional and capable without being arrogant. "
                        "Ensure the tone is positive and forward-looking.",
            expected_output="A revised proposal with a confident and professional tone.",
            agent=agent,
            context=[context],
        )

    def review_and_edit(self, agent, context):
        return Task(
            description="Perform a final review of the proposal. Check for any grammatical errors, spelling mistakes, or typos. "
                        "Ensure the proposal is clear, concise, and easy to read. "
                        "Finally, confirm that the proposal is under the 250-word limit.",
            expected_output="The final, polished proposal, ready to be sent to the client. It must be perfect.",
            agent=agent,
            context=[context],
        )
