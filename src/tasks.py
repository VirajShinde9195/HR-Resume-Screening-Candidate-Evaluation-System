# from crewai import Task


# class HRTasks:
#     """
#     Creates all tasks for the HR Resume Screening Workflow.
#     """

#     @staticmethod
#     def analyze_resume(agent, resume_text):
#         return Task(
#             description=f"""
# You are provided with the following candidate resume.

# ==========================
# {resume_text}
# ==========================

# Analyze the resume carefully and extract:

# 1. Candidate Name
# 2. Email
# 3. Phone Number
# 4. Education
# 5. Work Experience
# 6. Projects
# 7. Certifications
# 8. Internship Experience
# 9. Professional Summary

# Return everything in a structured format.
# """,
#             expected_output="""
# A structured Resume Summary including:

# - Candidate Information
# - Education
# - Experience
# - Projects
# - Certifications
# - Professional Summary
# """,
#             agent=agent,
#         )

#     @staticmethod
#     def extract_skills(agent, resume_task):
#         return Task(
#             description="""
# Using the Resume Summary from the previous task, identify all candidate skills.

# Extract:

# • Programming Languages

# • Frameworks

# • Libraries

# • Databases

# • Developer Tools

# • Cloud Platforms

# • Soft Skills

# • Technical Skills

# • Certifications

# Organize everything into separate categories.
# """,
#             expected_output="""
# Structured Skill Profile containing:

# - Technical Skills
# - Soft Skills
# - Programming Languages
# - Frameworks
# - Libraries
# - Databases
# - Tools
# - Certifications
# """,
#             agent=agent,
#             context=[resume_task]
#         )

#     @staticmethod
#     def evaluate_candidate(agent, skill_task):
#         return Task(
#             description="""
# Evaluate the candidate professionally.

# Consider:

# Education

# Experience

# Projects

# Skills

# Certifications

# Internships

# Communication Ability

# Problem Solving

# Assign score out of 100.

# Also provide:

# Strengths

# Weaknesses

# Improvement Suggestions

# Final Recommendation
# """,
#             expected_output="""
# Candidate Evaluation Report

# Score /100

# Strengths

# Weaknesses

# Recommendation
# """,
#             agent=agent,
#             context=[skill_task]
#         )

#     @staticmethod
#     def generate_questions(agent, evaluation_task):
#         return Task(
#             description="""
# Generate interview questions according to candidate profile.

# Generate:

# 5 HR Questions

# 5 Technical Questions

# 5 Coding Questions

# 5 Scenario-Based Questions

# Questions should match the candidate's skill level.
# """,
#             expected_output="""
# 20 Interview Questions

# 5 HR

# 5 Technical

# 5 Coding

# 5 Scenario Based
# """,
#             agent=agent,
#             context=[evaluation_task]
#         )

#     @staticmethod
#     def hr_decision(agent, evaluation_task):
#         return Task(
#             description="""
# Review candidate evaluation carefully.

# Choose ONLY ONE decision:

# 1. Shortlist

# 2. Hold

# 3. Reject

# Provide proper justification.
# """,
#             expected_output="""
# Hiring Recommendation

# Decision

# Reason

# Next Step
# """,
#             agent=agent,
#             context=[evaluation_task]
#         )

#     @staticmethod
#     def generate_email(agent, decision_task):
#         return Task(
#             description="""
# Generate a professional HR email based on the hiring decision.

# If Shortlisted:
# Invite candidate for interview.

# If Hold:
# Politely inform candidate.

# If Reject:
# Send professional rejection email.
# """,
#             expected_output="""
# Professional HR Email
# """,
#             agent=agent,
#             context=[decision_task]
#         )

#     @staticmethod
#     def generate_report(
#         agent,
#         resume_task,
#         skill_task,
#         evaluation_task,
#         question_task,
#         decision_task,
#         email_task
#     ):
#         return Task(
#             description="""
# Create the Final Candidate Assessment Report.

# Include the following sections:

# 1. Candidate Summary

# 2. Skills Profile

# 3. Candidate Evaluation

# 4. Interview Questions

# 5. Hiring Recommendation

# 6. Email Draft

# The report should be professional, structured, and ready for HR review.
# """,
#             expected_output="""
# Final Candidate Assessment Report
# """,
#             agent=agent,
#             context=[
#                 resume_task,
#                 skill_task,
#                 evaluation_task,
#                 question_task,
#                 decision_task,
#                 email_task
#             ]
#         )
from crewai import Task


class HRTasks:

    @staticmethod
    def analyze_resume(agent, resume_text):
        return Task(
            description=f"""
You are an expert HR Resume Analyzer.

Analyze the following resume carefully.

==========================
{resume_text}
==========================

Extract the following information accurately.

1. Candidate Name
2. Email Address
3. Phone Number
4. LinkedIn Profile
5. GitHub Profile
6. Portfolio
7. Education
8. Internship Experience
9. Work Experience
10. Projects
11. Certifications
12. Research Papers
13. Achievements
14. Technical Skills
15. Professional Summary

Do not miss any information.
If information is unavailable write "Not Mentioned".
""",
            expected_output="""
A professional Resume Summary with the following sections:

Candidate Information

Education

Internships

Work Experience

Projects

Research Papers

Achievements

Certifications

Technical Skills

Professional Summary
""",
            agent=agent,
        )

    @staticmethod
    def extract_skills(agent, resume_task):
        return Task(
            description="""
Using the Resume Summary, identify every skill.

Categorize them into:

Programming Languages

Frameworks

Libraries

Databases

Cloud Platforms

Developer Tools

Analytics Skills

Machine Learning Skills

Visualization Tools

APIs

Soft Skills

Certifications

Only include skills present in the resume.
""",
            expected_output="""
Professional Skill Matrix

Programming Languages

Frameworks

Libraries

Databases

Developer Tools

Cloud

Analytics

Visualization

APIs

Soft Skills

Certifications
""",
            context=[resume_task],
            agent=agent,
        )

    @staticmethod
    def evaluate_candidate(agent, skill_task):
        return Task(
            description="""
Evaluate the candidate using the following scoring system.

Education : 20 Marks

Experience : 15 Marks

Projects : 25 Marks

Technical Skills : 20 Marks

Certifications : 10 Marks

Communication & Leadership : 10 Marks

Total : 100 Marks

Provide:

Overall Score

Detailed Score Breakdown

Strengths

Weaknesses

Improvement Suggestions

Career Suitability

Final Recommendation
""",
            expected_output="""
Candidate Evaluation Report

Overall Score : XX /100

Score Breakdown

Education

Experience

Projects

Technical Skills

Certifications

Communication

Strengths

Weaknesses

Improvement Suggestions

Career Suitability

Recommendation
""",
            context=[skill_task],
            agent=agent,
        )

    @staticmethod
    def generate_questions(agent, evaluation_task):
        return Task(
            description="""
Generate interview questions according to candidate profile.

Generate exactly:

5 HR Questions

5 Technical Questions

5 Coding Questions

5 Scenario Based Questions

Questions should match the technologies mentioned in the resume.
Avoid generic questions.
""",
            expected_output="""
Interview Questions

HR Questions

Technical Questions

Coding Questions

Scenario Based Questions
""",
            context=[evaluation_task],
            agent=agent,
        )

    @staticmethod
    def hr_decision(agent, evaluation_task):
        return Task(
            description="""
Review the candidate evaluation.

Choose only one hiring decision.

Shortlist

Hold

Reject

Explain:

Reason

Hiring Priority

Expected Role

Notice Period Assumption

Salary Suitability (if possible)

Final Recommendation
""",
            expected_output="""
Hiring Decision

Decision

Reason

Hiring Priority

Suggested Role

Recommendation
""",
            context=[evaluation_task],
            agent=agent,
        )

    @staticmethod
    def generate_email(agent, decision_task):
        return Task(
            description="""
Generate a professional HR email.

If shortlisted,
generate interview invitation.

If hold,
generate waiting email.

If rejected,
generate professional rejection email.

Include:

Subject

Greeting

Body

Closing

HR Signature
""",
            expected_output="""
Professional HR Email

Subject

Greeting

Body

Closing
""",
            context=[decision_task],
            agent=agent,
        )

    @staticmethod
    def generate_report(
        agent,
        resume_task,
        skill_task,
        evaluation_task,
        question_task,
        decision_task,
        email_task
    ):
        return Task(
            description="""
Prepare the FINAL Candidate Assessment Report.

The report MUST contain these sections.

======================================

1. Candidate Information

2. Resume Summary

3. Skill Matrix

4. Candidate Evaluation

5. Score Card

6. Strengths

7. Weaknesses

8. Improvement Suggestions

9. Career Suitability

10. Interview Questions

11. Hiring Decision

12. Professional HR Email

13. Executive Summary

======================================

Format professionally using proper headings and bullet points.

Do not skip any section.
""",
            expected_output="""
A complete HR Candidate Assessment Report ready for hiring managers,
containing all required sections in a structured and professional format.
""",
            context=[
                resume_task,
                skill_task,
                evaluation_task,
                question_task,
                decision_task,
                email_task,
            ],
            agent=agent,
        )