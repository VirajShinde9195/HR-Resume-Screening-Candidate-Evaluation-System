from crewai import Crew, Process

from src.agents import HRAgents
from src.tasks import HRTasks


class HRCrew:

    @staticmethod
    def build(resume_text):

        # ==========================
        # Create Agents
        # ==========================

        resume_agent = HRAgents.resume_analyzer()

        skill_agent = HRAgents.skill_extractor()

        evaluation_agent = HRAgents.candidate_evaluator()

        question_agent = HRAgents.interview_question_generator()

        decision_agent = HRAgents.hr_decision_agent()

        email_agent = HRAgents.email_generator()

        report_agent = HRAgents.report_generator()

        # ==========================
        # Create Tasks
        # ==========================

        resume_task = HRTasks.analyze_resume(
            resume_agent,
            resume_text
        )

        skill_task = HRTasks.extract_skills(
            skill_agent,
            resume_task
        )

        evaluation_task = HRTasks.evaluate_candidate(
            evaluation_agent,
            skill_task
        )

        question_task = HRTasks.generate_questions(
            question_agent,
            evaluation_task
        )

        decision_task = HRTasks.hr_decision(
            decision_agent,
            evaluation_task
        )

        email_task = HRTasks.generate_email(
            email_agent,
            decision_task
        )

        report_task = HRTasks.generate_report(
            report_agent,
            resume_task,
            skill_task,
            evaluation_task,
            question_task,
            decision_task,
            email_task
        )

        # ==========================
        # Build Crew
        # ==========================

        crew = Crew(

            agents=[
                resume_agent,
                skill_agent,
                evaluation_agent,
                question_agent,
                decision_agent,
                email_agent,
                report_agent
            ],

            tasks=[
                resume_task,
                skill_task,
                evaluation_task,
                question_task,
                decision_task,
                email_task,
                report_task
            ],

            process=Process.sequential,

            verbose=True

        )

        return crew