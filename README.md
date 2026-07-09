# HR Resume Screening & Candidate Evaluation System

## Developer

Viraj Shinde

---

## Project Overview

This project is an AI-powered HR Resume Screening & Candidate Evaluation System developed using CrewAI and Groq (Llama 3.3 70B).

The system automatically:

- Reads Resume PDF
- Extracts Candidate Information
- Identifies Technical Skills
- Evaluates Candidate
- Generates Interview Questions
- Makes HR Hiring Decision
- Generates HR Email
- Creates Final Candidate Assessment Report (PDF)

---

## Technologies Used

- Python 3.10
- CrewAI
- Groq API
- Llama 3.3 70B
- ReportLab
- PDFPlumber

---

## Project Structure

```
Internship_HR_Automation
│
├── config
├── reports
├── resumes
├── src
├── tools
├── requirements.txt
├── README.md
└── .env.example
```

---

## Installation

Create Virtual Environment

```
python -m venv venv
```

Activate Environment

Windows

```
venv\Scripts\activate
```

Install Dependencies

```
pip install -r requirements.txt
```

---

## Environment Variables

Create a file named

```
.env
```

Add

```
GROQ_API_KEY=your_groq_api_key
MODEL_NAME=llama-3.3-70b-versatile
```

---

## Run Project

```
python -m src.main
```

---

## Output

After successful execution:

```
reports/

Candidate_Assessment_Report.pdf

Candidate_Assessment_Report.txt
```

---

## Features

✔ Resume Analysis

✔ Skill Extraction

✔ Candidate Evaluation

✔ Interview Question Generation

✔ HR Decision

✔ HR Email Generation

✔ PDF Report Generation

---

Thank You