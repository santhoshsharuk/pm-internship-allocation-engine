              ┌────────────────────┐
              │   User Browser     │
              └─────────┬──────────┘
                        │ HTTPS
                        ▼
              ┌────────────────────┐
              │  Cloud Load Balancer│
              └─────────┬──────────┘
                        ▼
              ┌────────────────────┐
              │ FastAPI Server     │
              │ (Docker Container) │
              └─────────┬──────────┘
                        │
        ┌───────────────┼───────────────┐
        ▼                               ▼
Gemini API                      Internship DB / CSV
(Google Cloud)                  (Cloud Storage / DB)





                    ┌──────────────────────┐
                    │      Frontend        │
                    │ (Resume Upload UI)   │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      FastAPI         │
                    │  Backend Application │
                    └──────────┬───────────┘
                               │
        ┌──────────────────────┼──────────────────────┐
        │                      │                      │
        ▼                      ▼                      ▼
┌───────────────┐     ┌──────────────────┐    ┌────────────────┐
│ Gemini 2.5    │     │ Internship CSV   │    │ Logging &      │
│ Flash API     │     │ Loader (Pandas)  │    │ Monitoring     │
│ (Resume AI)   │     │                  │    │                │
└───────────────┘     └──────────────────┘    └────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Rule-Based Matching  │
                    │ & Scoring Engine     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Top-N Filtering      │
                    │ (Top 10 Internships) │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Gemini Re-Ranking    │
                    │ (Semantic Matching)  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Final Ranked Output  │
                    │ (Top 5 Internships)  │
                    └──────────────────────┘