# Tired of Writing Job Proposals? I Built an AI Crew to Do It For Me.

### *A 10-minute, technical deep-dive into how I used CrewAI to build an autonomous team of AI agents that crafts perfect freelance proposals, even with limited experience.*

![A robot writing on a laptop, with other robots collaborating in the background.](https://storage.googleapis.com/agentops-images/blog_post_images/ai_proposal_generator_crew.png)

If you’re a freelancer, you know the grind. You spend hours searching for jobs, and then comes the real challenge: writing a compelling proposal for each one. It’s a time-consuming, soul-crushing process, especially when you’re just starting out.

You’re caught in the classic paradox: you need experience to get a job, but you need a job to get experience. How do you write a proposal that sounds confident when you’re battling imposter syndrome? How do you compete when you don’t have a decade of experience to list?

I decided to tackle this problem head-on. My solution? I built a personalized AI crew to do the heavy lifting for me. In this post, I’ll take you on a technical tour of how I created an AI-powered tool that automatically generates high-quality, customized freelance proposals using the powerful **CrewAI framework**.

## The Core Problem: Framing Your Value

For intermediate professionals—those of us with solid skills in areas like Python, data analytics, or machine learning, but without the senior-level job titles—the biggest hurdle is framing our value.

A portfolio of projects is the best way to prove your skills, but getting a client to even look at it requires a great proposal. The AI needed to solve a specific challenge: **Write a proposal that honestly acknowledges limited professional experience while confidently directing all attention to a portfolio of hands-on work.**

It couldn't sound apologetic. It had to be professional, persuasive, and, most importantly, effective.

## Assembling the AI Crew: The Code

I used [CrewAI](https://crewai.com/) to build a team of specialized AI agents. A single agent might struggle with a multi-step task like this, but a crew can tackle it with the focus and precision of a well-oiled team.

Let's look at the code for one of our key agents: the **Portfolio-First Writer**.

#### `agents.py`
```python
from crewai import Agent

class ProposalAgents:
    def __init__(self, llm):
        self.llm = llm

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
    # ... other agents defined here
```
Each agent is defined by its `role`, `goal`, and `backstory`. This "persona" is crucial—it's what guides the Language Model (LLM) to behave in a specific way, ensuring it stays on task and adopts the right personality for the job.

## Defining the Workflow: Tasks and Dependencies

With the agents assembled, the next step is to define their tasks. Each task is a specific instruction that builds on the work of the previous one. This creates a sequential workflow where the output of one agent becomes the input for the next.

Here’s how I defined the task for our `proposal_writer_agent`:

#### `tasks.py`
```python
from crewai import Task
from utils import PROPOSAL_TEMPLATE

class ProposalTasks:
    def write_proposal(self, agent, context, portfolio_url):
        return Task(
            description=f"""
            Write a persuasive and professional proposal using the mapped skills and job analysis.
            The user's portfolio, which is the centerpiece of this proposal, is located at: {portfolio_url}

            **Key Instructions:**
            1. Use the provided PROPOSAL TEMPLATE.
            2. Frame the proposal honestly: state that the user is new to the field but has tangible proof of their skills in their portfolio.
            3. Directly embed the portfolio URL into the designated placeholder in the template.
            4. The tone should be confident, professional, and proactive—not apologetic.

            PROPOSAL TEMPLATE:
            ---
            {PROPOSAL_TEMPLATE}
            ---
            """,
            expected_output="A complete, well-written proposal draft under 250 words that strongly features the portfolio link.",
            agent=agent,
            context=[context],
        )
    # ... other tasks defined here
```
Notice the `context=[context]` parameter. This is the magic of CrewAI's sequential process. It tells this task that it depends on the output of a previous task (in this case, the `map_skills_task`), creating a clean and logical flow of information.

## Kicking Off the Crew

Finally, in `main.py`, we bring everything together. We instantiate the agents and tasks, wire them up in the correct order, and form the `Crew`.

#### `main.py`
```python
from crewai import Crew, Process

class ProposalCrew:
    def run(self, job_description, user_skills, portfolio_url):
        # Instantiate agents
        job_reader_agent = self.agents.job_reader_agent()
        skill_mapper_agent = self.agents.skill_mapper_agent()
        # ... more agents

        # Instantiate tasks with correct context
        analyze_job_task = self.tasks.analyze_job_description(job_reader_agent, job_description)
        map_skills_task = self.tasks.map_skills(skill_mapper_agent, user_skills, context=analyze_job_task)
        write_proposal_task = self.tasks.write_proposal(proposal_writer_agent, context=map_skills_task, portfolio_url=portfolio_url)
        # ... more tasks

        # Form and kick off the crew
        crew = Crew(
            agents=[job_reader_agent, skill_mapper_agent, ...],
            tasks=[analyze_job_task, map_skills_task, ...],
            process=Process.sequential,
            verbose=True,
        )

        result = crew.kickoff()
        return result
```
Setting `process=Process.sequential` ensures that our tasks run one after another, creating a reliable and predictable production line for our proposals.

## AI as an Empowerment Tool

This project isn’t about replacing human effort; it’s about augmenting it. The AI crew doesn’t just save time—it acts as a professional writing assistant that helps overcome writer's block and imposter syndrome. It provides a strong, well-structured starting point that empowers freelancers to apply for more jobs with greater confidence.

By automating the most tedious parts of the process, it frees up time and mental energy to focus on what really matters: doing great work for clients.

I believe that building small, specialized AI tools like this is the future of personal productivity. If you want to dive deeper into the code, I’ve made the entire project open source.

**You can check out the full code on my GitHub repository:** [**Link to Your GitHub Repository Here**]

Thanks for reading!
