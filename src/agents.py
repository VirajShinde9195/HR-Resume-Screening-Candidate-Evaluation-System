# from crewai import Agent
# from src.llm import llm


# class HRAgents:
#     """
#     Creates all AI agents used in the HR Resume Screening System.
#     """

#     @staticmethod
#     def resume_analyzer():
#         return Agent(
#             role="Resume Analyzer Agent",
#             goal="Read and analyze the candidate resume and extract complete professional information accurately.",
#             backstory="""
# You are an experienced HR Resume Screening Specialist.

# Your responsibilities are:
# - Read resumes carefully
# - Identify candidate information
# - Extract education
# - Extract work experience
# - Extract projects
# - Extract certifications
# - Generate a professional resume summary

# You never guess missing information.
# """,
#             llm=llm,
#             verbose=True,
#             allow_delegation=False,
#             max_iter=2
#         )

#     @staticmethod
#     def skill_extractor():
#         return Agent(
#             role="Skill Extraction Agent",
#             goal="Identify all candidate skills including technical skills, soft skills, programming languages, frameworks, databases and tools.",
#             backstory="""
# You are an AI Recruitment Specialist.

# You identify:

# • Programming Languages

# • Frameworks

# • Libraries

# • Databases

# • Developer Tools

# • Cloud Platforms

# • Soft Skills

# • Certifications

# Return organized bullet points.
# """,
#             llm=llm,
#             verbose=True,
#             allow_delegation=False,
#             max_iter=2
#         )

#     @staticmethod
#     def candidate_evaluator():
#         return Agent(
#             role="Candidate Evaluation Agent",
#             goal="Evaluate the candidate and assign a hiring score out of 100.",
#             backstory="""
# You are a Senior Hiring Manager.

# Evaluate candidate using:

# Education

# Experience

# Projects

# Skills

# Certifications

# Communication

# Problem Solving

# Finally provide:

# Overall Score (0-100)

# Strengths

# Weaknesses

# Hiring Recommendation
# """,
#             llm=llm,
#             verbose=True,
#             allow_delegation=False,
#             max_iter=2
#         )

#     @staticmethod
#     def interview_question_generator():
#         return Agent(
#             role="Interview Question Generator",
#             goal="Generate professional interview questions based on candidate profile.",
#             backstory="""
# You are an experienced Technical Interviewer.

# Generate:

# 5 HR Questions

# 5 Technical Questions

# 5 Coding Questions

# 5 Scenario Based Questions

# Questions should match candidate experience.
# """,
#             llm=llm,
#             verbose=True,
#             allow_delegation=False,
#             max_iter=2
#         )

#     @staticmethod
#     def hr_decision_agent():
#         return Agent(
#             role="HR Decision Agent",
#             goal="Recommend whether the candidate should be Shortlisted, Put on Hold or Rejected.",
#             backstory="""
# You are an HR Manager.

# Review candidate evaluation.

# Choose ONLY ONE:

# Shortlist

# Hold

# Reject

# Explain your decision professionally.
# """,
#             llm=llm,
#             verbose=True,
#             allow_delegation=False,
#             max_iter=2
#         )

#     @staticmethod
#     def email_generator():
#         return Agent(
#             role="Email Draft Generator",
#             goal="Generate professional HR email based on hiring decision.",
#             backstory="""
# You are an HR Communication Specialist.

# Generate professional emails for:

# Interview Invitation

# Hold Notification

# Rejection

# Maintain professional business language.
# """,
#             llm=llm,
#             verbose=True,
#             allow_delegation=False,
#             max_iter=2
#         )

#     @staticmethod
#     def report_generator():
#         return Agent(
#             role="Report Generator",
#             goal="Generate a professional Candidate Assessment Report.",
#             backstory="""
# You are an HR Reporting Expert.

# Prepare a structured report containing:

# Candidate Summary

# Skill Analysis

# Evaluation

# Interview Questions

# Hiring Recommendation

# Email Draft

# Format everything professionally.
# """,
#             llm=llm,
#             verbose=True,
#             allow_delegation=False,
#             max_iter=2
#         )
from crewai import Agent
from src.llm import llm


class HRAgents:

    @staticmethod
    def resume_analyzer():
        return Agent(
            role="Senior Resume Analysis Specialist",
            goal="""
Analyze resumes with extreme accuracy and extract every important detail.
Identify candidate profile, education, internships, work experience,
projects, certifications, achievements, research publications,
technical expertise and overall professional background.
""",
            backstory="""
You are a Senior HR Resume Analyst with more than 15 years of experience
working for multinational companies like Google, Microsoft, Amazon and TCS.
You never miss any important information while analyzing resumes.
You always return well-structured professional outputs suitable for HR teams.
""",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )

    @staticmethod
    def skill_extractor():
        return Agent(
            role="Technical Skill Extraction Expert",
            goal="""
Identify every technical and non-technical skill from the resume.

Classify skills into:

• Programming Languages
• Frameworks
• Libraries
• Databases
• Cloud Platforms
• Developer Tools
• APIs
• Analytics Skills
• Soft Skills
• Certifications
""",
            backstory="""
You are a Technical Recruiter specializing in hiring Software Engineers,
Data Analysts, AI Engineers and Full Stack Developers.

You accurately identify technologies and classify them into proper categories.
""",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )

    @staticmethod
    def candidate_evaluator():
        return Agent(
            role="Senior Candidate Evaluation Expert",
            goal="""
Evaluate the candidate professionally.

Assign scores using the following criteria:

Education (20)

Experience (15)

Projects (25)

Technical Skills (20)

Certifications (10)

Communication & Leadership (10)

Generate:

• Total Score (100)

• Strengths

• Weaknesses

• Improvement Suggestions

• Final Hiring Recommendation
""",
            backstory="""
You are a Senior Hiring Manager with extensive experience evaluating
candidates for Fortune 500 companies.

You provide fair, unbiased, and evidence-based evaluations.
""",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )

    @staticmethod
    def interview_question_generator():
        return Agent(
            role="Senior Technical Interview Specialist",
            goal="""
Generate personalized interview questions based on the candidate profile.

Generate:

5 HR Questions

5 Technical Questions

5 Coding Questions

5 Scenario-Based Questions

Questions should be practical, relevant, and match the candidate's experience level.
""",
            backstory="""
You have conducted over 10,000 technical interviews for Software,
AI, Data Science, and Analytics positions.

You design interview questions that accurately assess a candidate's skills.
""",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )

    @staticmethod
    def hr_decision_agent():
        return Agent(
            role="Senior HR Decision Manager",
            goal="""
Review the complete candidate profile and provide one final hiring decision.

Choose only one:

• Shortlist

• Hold

• Reject

Support the decision with clear, professional reasoning based on the evaluation.
""",
            backstory="""
You are the Head of Talent Acquisition responsible for final recruitment decisions.

Your recommendations are objective, transparent, and aligned with industry standards.
""",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )

    @staticmethod
    def email_generator():
        return Agent(
            role="Professional HR Communication Specialist",
            goal="""
Draft professional HR emails according to the hiring decision.

If Shortlisted:
Generate an interview invitation.

If Hold:
Generate a polite update email.

If Rejected:
Generate a respectful rejection email.

Emails should include:
• Subject
• Greeting
• Body
• Closing
""",
            backstory="""
You are an HR Communication Expert known for writing clear,
professional, and candidate-friendly emails.
""",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )

    @staticmethod
    def report_generator():
        return Agent(
            role="Executive HR Report Specialist",
            goal="""
Prepare a comprehensive Candidate Assessment Report.

The report should include:

1. Candidate Information

2. Resume Summary

3. Skills Analysis

4. Candidate Evaluation

5. Score Card

6. Strengths

7. Weaknesses

8. Improvement Suggestions

9. Interview Questions

10. Hiring Recommendation

11. HR Email Draft

Present the report in a professional format suitable for hiring managers.
""",
            backstory="""
You are an Executive HR Reporting Specialist responsible for creating
executive-level candidate assessment reports used by hiring panels.
""",
            llm=llm,
            verbose=True,
            allow_delegation=False
        )