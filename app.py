import streamlit as st
from main import ProposalCrew

def run_ui():
    st.set_page_config(page_title="AI Proposal Generator", page_icon="🤖")
    st.title("🤖 AI-Powered Proposal Generator")
    st.markdown(
        "Enter the job details, your skills, and a link to your portfolio to generate the perfect proposal."
    )

    st.header("Step 1: Enter Your Portfolio URL")
    portfolio_url = st.text_input(
        "Provide a link to your online portfolio (e.g., GitHub, Behance, personal site).",
        placeholder="https://github.com/your-username",
    )

    st.header("Step 2: Enter the Job Description")
    job_description = st.text_area(
        "Paste the full job description from the freelance website here.",
        height=200,
        placeholder="e.g., 'We are looking for a freelance Data Entry Specialist...'",
    )

    st.header("Step 3: Enter Your Skills")
    user_skills = st.text_area(
        "List your key transferable skills. Focus on what you can bring to the role.",
        height=150,
        placeholder="e.g., 'Excellent communication skills, proficient in Excel...'",
    )

    if st.button("✨ Generate Proposal", type="primary"):
        if not all([portfolio_url, job_description, user_skills]):
            st.error("Please fill in all three fields: Portfolio URL, Job Description, and Your Skills.")
        else:
            with st.spinner("🤖 The AI crew is on the job... Please wait a moment."):
                try:
                    # Instantiate and run the crew
                    proposal_crew = ProposalCrew()
                    final_proposal = proposal_crew.run(job_description, user_skills, portfolio_url)

                    # Display the result
                    st.header("🎉 Your Proposal is Ready!")
                    st.markdown(final_proposal)

                    # Add a copy-to-clipboard button for convenience
                    st.code(final_proposal, language=None)
                    st.success("Proposal generated successfully!")

                except Exception as e:
                    st.error(f"An error occurred: {e}")

if __name__ == "__main__":
    run_ui()
