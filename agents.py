from crewai import Agent

class ProposalAgents:
    def __init__(self, llm):
        self.llm = llm

    def job_reader_agent(self):
        return Agent(
            role="Job Description Analyst",
            goal="Carefully read and analyze the job description to extract key requirements, technologies, and responsibilities.",
            backstory=(
                "You are an expert in understanding technical and non-technical job postings. "
                "Your task is to dissect a job description, identify the most critical needs of the client, "
                "and provide a summarized, actionable list of requirements for the team."
            ),
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
        )

    def skill_mapper_agent(self):
        return Agent(
            role="Skills Mapping Specialist",
            goal="Map the user's existing skills to the requirements of the job description.",
            backstory=(
                "You are a career coach with a knack for finding the hidden connections between a person's experience "
                "and a job's needs. You can identify transferable skills and present them in a way that "
                "highlights their value for a new role, even if the person lacks direct experience."
            ),
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
        )

    def proposal_writer_agent(self):
        return Agent(
            role="Portfolio-First Proposal Writer",
            goal="Write a clear and confident proposal that frames the user's skills through their project portfolio.",
            backstory=(
                "You are a specialist in writing for talented newcomers. You understand that for those with limited job experience, "
                "a strong project portfolio is the best evidence of skill. Your craft is to write honest, professional proposals "
                "that direct attention to the user's proven work, inspiring confidence in their abilities."
            ),
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
        )

    def confidence_coach_agent(self):
        return Agent(
            role="Confidence and Tone Coach",
            goal="Review the proposal to ensure it sounds confident, professional, and honest, avoiding apologetic or insecure language.",
            backstory=(
                "You are a communication expert who helps people project confidence. You specialize in refining "
                "written communication to be more impactful. Your job is to read between the lines and adjust the "
                "tone of the proposal to be strong and positive without overstating capabilities."
            ),
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
        )

    def review_agent(self):
        return Agent(
            role="Quality Assurance Editor",
            goal="Perform a final review of the proposal for grammatical errors, clarity, and adherence to the required length (under 250 words).",
            backstory=(
                "You are a meticulous editor with an eye for detail. Nothing gets past you. You ensure every piece of "
                "writing is grammatically perfect, easy to understand, and meets all formatting requirements. "
                "Your final approval is the last step before the proposal is ready."
            ),
            verbose=True,
            allow_delegation=False,
            llm=self.llm,
        )
