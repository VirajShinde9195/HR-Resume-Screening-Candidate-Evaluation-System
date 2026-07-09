# import os
# import traceback

# from tools.pdf_reader import PDFReader
# from tools.report_generator import ReportGenerator
# from src.crew import HRCrew


# def main():

#     print("=" * 70)
#     print("      HR Resume Screening & Candidate Evaluation System")
#     print("=" * 70)

#     # Resume Location
#     resume_path = "resumes/sample_resume.pdf"

#     if not os.path.exists(resume_path):
#         print("\n❌ Resume not found!")
#         print(f"Expected Location: {resume_path}")
#         return

#     # Read Resume
#     print("\n📄 Reading Resume PDF...")

#     resume_text = PDFReader.extract_text(resume_path)

#     if not resume_text.strip():
#         print("❌ Resume is empty.")
#         return

#     print("✅ Resume Loaded Successfully.")

#     # Build Crew
#     print("\n🚀 Starting CrewAI Workflow...\n")

#     crew = HRCrew.build(resume_text)

#     result = None

#     try:
#         result = crew.kickoff()

#     except Exception as e:
#         print("\n❌ Crew Execution Failed!\n")
#         traceback.print_exc()
#         return

#     print("\n")
#     print("=" * 70)
#     print("FINAL CANDIDATE REPORT")
#     print("=" * 70)

#     print(result)

#     # Generate PDF Report
#     try:
#         print("\n📄 Generating PDF Report...")

#         ReportGenerator.generate_report(
#             candidate_report=str(result),
#             output_path="reports/Candidate_Assessment_Report.pdf"
#         )

#         print("\n✅ PDF Report Generated Successfully.")
#         print("📁 reports/Candidate_Assessment_Report.pdf")

#     except Exception:
#         print("\n❌ PDF Generation Failed")
#         traceback.print_exc()


# if __name__ == "__main__":
#     main()

import os
import traceback

from tools.pdf_reader import PDFReader
from tools.report_generator import ReportGenerator
from src.crew import HRCrew


def main():

    print("\n" + "=" * 80)
    print("        HR Resume Screening & Candidate Evaluation System")
    print("=" * 80)

    # ----------------------------------------------------
    # Resume Path
    # ----------------------------------------------------

    resume_path = "resumes/sample_resume.pdf"

    if not os.path.exists(resume_path):
        print("\n❌ ERROR: Resume file not found.")
        print(f"Expected Path : {resume_path}")
        return

    # ----------------------------------------------------
    # Read Resume
    # ----------------------------------------------------

    print("\n📄 Reading Resume...")

    resume_text = PDFReader.extract_text(resume_path)

    if not resume_text.strip():
        print("❌ Resume is empty.")
        return

    print("✅ Resume Loaded Successfully.")

    # ----------------------------------------------------
    # Build Crew
    # ----------------------------------------------------

    print("\n🤖 Creating AI HR Agents...")

    crew = HRCrew.build(resume_text)

    print("✅ Crew Created Successfully.")

    # ----------------------------------------------------
    # Execute Crew
    # ----------------------------------------------------

    print("\n🚀 Starting Resume Analysis...\n")

    try:

        result = crew.kickoff()

    except Exception:

        print("\n❌ Crew Execution Failed\n")

        traceback.print_exc()

        return

    # ----------------------------------------------------
    # Display Report
    # ----------------------------------------------------

    print("\n" + "=" * 80)
    print("                FINAL CANDIDATE ASSESSMENT REPORT")
    print("=" * 80)

    print(result)

    # ----------------------------------------------------
    # Save TXT Report
    # ----------------------------------------------------

    os.makedirs("reports", exist_ok=True)

    txt_path = "reports/Candidate_Assessment_Report.txt"

    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(str(result))

    print("\n✅ Text Report Saved")

    print(txt_path)

    # ----------------------------------------------------
    # Generate PDF
    # ----------------------------------------------------

    print("\n📄 Generating PDF Report...")

    pdf_path = "reports/Candidate_Assessment_Report.pdf"

    try:

        ReportGenerator.generate_report(

            candidate_report=str(result),

            output_path=pdf_path

        )

        print("✅ PDF Report Generated Successfully.")

        print(pdf_path)

    except Exception:

        print("\n❌ PDF Generation Failed")

        traceback.print_exc()

    # ----------------------------------------------------
    # Finish
    # ----------------------------------------------------

    print("\n" + "=" * 80)
    print("🎉 HR Resume Screening Completed Successfully")
    print("=" * 80)

    print("\nGenerated Files")

    print("✔ Candidate_Assessment_Report.txt")

    print("✔ Candidate_Assessment_Report.pdf")

    print("\nThank you for using HR Resume Screening System.\n")


if __name__ == "__main__":
    main()