ai-internship-matching/
│
├── app/
│   │
│   ├── main.py                  # FastAPI entry point
│   │
│   ├── config/
│   │   ├── settings.py          # Environment variables
│   │   └── constants.py         # Global constants
│   │
│   ├── routes/
│   │   ├── match.py             # /match-internships endpoint
│   │   └── health.py            # Health check endpoint
│   │
│   ├── services/
│   │   ├── gemini_service.py    # Gemini 2.5 Flash integration
│   │   ├── resume_service.py    # Resume processing logic
│   │   ├── internship_service.py# Internship CSV loader
│   │   ├── matching_engine.py   # Scoring & ranking logic
│   │   └── reranker.py          # Gemini semantic re-ranking
│   │
│   ├── models/
│   │   ├── request_models.py    # Pydantic request schemas
│   │   └── response_models.py   # API response schemas
│   │
│   ├── utils/
│   │   ├── skill_normalizer.py  # Skill cleaning logic
│   │   ├── validators.py        # Input validation
│   │   └── logger.py            # Logging configuration
│   │
│   └── data/
│       └── internships.csv      # Internship dataset
│
├── tests/
│   ├── test_matching.py
│   ├── test_gemini.py
│   └── test_api.py
│
├── scripts/
│   ├── generate_sample_data.py
│   └── migrate_csv_to_db.py
│
├── .env                         # API keys & secrets
├── requirements.txt             # Python dependencies
├── Dockerfile                   # Containerization
├── README.md                    # Project overview
├── plan.md
├── prd.md
├── architecture_diagram.md
└── file_dir_struct.md