Product Requirements Document (PRD)
AI-Based Internship Matching & Allocation System

(Using Internship CSV + Resume JSON + Gemini 2.5 Flash)

1️⃣ Product Overview
🎯 Product Name

AI Smart Internship Matching Engine

📌 Purpose

To build an AI-powered system that intelligently matches candidate resumes (JSON format) with internship opportunities (CSV dataset), ensuring accurate, scalable, fair, and explainable recommendations.

2️⃣ Problem Statement

Large-scale internship programs struggle with:

Manual matching inefficiencies

Skill mismatches

Location and preference conflicts

Capacity allocation issues

Lack of transparency

Scalability challenges

A smart, automated system is required to:

Analyze multi-dimensional data

Rank compatibility

Ensure fairness

Optimize allocation

3️⃣ Goals & Objectives
Primary Goals

Deliver top internship matches based on resume

Use AI (Gemini 2.5 Flash) for intelligent understanding

Ensure scalable architecture

Maintain fairness and transparency

Success Metrics

≥ 85% skill alignment accuracy

≤ 2 seconds response time (for rule-based filtering)

≤ 5 seconds total response (with Gemini re-ranking)

≥ 90% internship capacity utilization

Positive user feedback score ≥ 4/5

4️⃣ Target Users
👨‍🎓 Candidates

Students applying for internships

Fresh graduates

🏢 Admin / Platform Operators

Internship program managers

University administrators

5️⃣ User Stories
Candidate

As a candidate, I want to upload my resume so that I receive relevant internship recommendations.

As a candidate, I want to understand why I was matched with a specific internship.

Admin

As an admin, I want automated matching to reduce manual workload.

As an admin, I want fair allocation without bias.

6️⃣ Functional Requirements
FR1 – Resume Input

Accept Resume JSON input

Validate required fields:

Skills

CGPA

Location preference

Domain interest

FR2 – Internship Data Handling

Load internship data from CSV

Parse required_skills column

Ensure capacity tracking

FR3 – AI Resume Structuring (Gemini 2.5 Flash)

System must:

Normalize skills

Classify domain

Standardize keywords

Identify seniority level

FR4 – Rule-Based Matching Engine

Calculate compatibility score:

Final Score =
  0.6 × Skill Match +
  0.2 × Location Match +
  0.2 × CGPA Eligibility
FR5 – Top-N Filtering

Filter top 10 internships using rule-based scoring

Avoid unnecessary Gemini API calls

FR6 – AI Semantic Re-Ranking

Use Gemini to:

Compare candidate profile with internship description

Return compatibility score (0–100)

Provide reasoning explanation

FR7 – Output Recommendation

Return:

Top 5 internships

Final compatibility score

AI explanation

Skill match percentage

FR8 – Fairness & Transparency

Do NOT use sensitive attributes (gender, religion, caste)

Log scoring breakdown

Provide explainable output

7️⃣ Non-Functional Requirements
Performance

Must handle 1,000+ internships

Scalable to 100,000+ candidates

Optimized API usage

Security

Resume data encrypted in transit

API key stored securely

Rate limiting implemented

Reliability

99% uptime target

Error handling for Gemini API failures

Scalability

CSV → future upgrade to PostgreSQL

Horizontal scaling ready

Caching layer support

8️⃣ System Architecture
Frontend (Resume Upload)
        ↓
FastAPI Backend
        ↓
Gemini 2.5 Flash (Resume Enhancement)
        ↓
Structured Candidate Profile
        ↓
Internship CSV Loader
        ↓
Rule-Based Scoring Engine
        ↓
Top 10 Filtering
        ↓
Gemini Semantic Re-Ranking
        ↓
Final Recommendation Output
9️⃣ API Design
Endpoint: POST /match-internships
Input:

Resume JSON

Output:
{
  "recommended_internships": [
    {
      "internship_id": "INT001",
      "company_name": "TechNova",
      "final_score": 0.89,
      "skill_match": 0.85,
      "ai_explanation": "Strong Python and ML alignment with required skills"
    }
  ]
}
🔟 Data Flow

Resume JSON received

Gemini enhances structure

Internship CSV loaded

Rule-based scoring

Top 10 filtered

Gemini re-ranks

Final output generated

1️⃣1️⃣ Constraints

Gemini API usage must be optimized (cost control)

CSV structure must remain consistent

Skill taxonomy must be standardized

1️⃣2️⃣ Risks & Mitigation
Risk	Mitigation
High API cost	Use hybrid filtering
Slow response	Pre-filter internships
Skill mismatch	Normalize skills using AI
Data inconsistency	Validation layer
1️⃣3️⃣ Future Enhancements

Embedding-based vector search

Reinforcement learning from feedback

Internship auto-allocation engine

Admin analytics dashboard

Bias detection monitoring

1️⃣4️⃣ MVP Scope

Included:

Resume JSON input

CSV internship matching

Rule-based scoring

Gemini re-ranking

Top 5 recommendations

Not Included:

Full seat allocation optimization

Multi-user concurrency scaling

Reservation quota logic

1️⃣5️⃣ Timeline
Week	Deliverable
Week 1	Basic matching engine
Week 2	Gemini integration
Week 3	Hybrid optimization
Week 4	Deployment
🎯 Final Vision

To build a scalable, intelligent, and fair AI-powered internship allocation system that enhances opportunity utilization while maintaining transparency and performance efficiency.