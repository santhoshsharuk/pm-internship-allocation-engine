"""Global constants for the matching engine."""

# ── Scoring Weights ──
SKILL_WEIGHT: float = 0.6
LOCATION_WEIGHT: float = 0.2
CGPA_WEIGHT: float = 0.2

# ── Skill Synonym Map ──
# Maps common abbreviations/variants to canonical form
SKILL_SYNONYMS: dict[str, str] = {
    "js": "javascript",
    "ts": "typescript",
    "py": "python",
    "ml": "machine learning",
    "dl": "deep learning",
    "ai": "artificial intelligence",
    "nlp": "natural language processing",
    "cv": "computer vision",
    "react.js": "react",
    "reactjs": "react",
    "node.js": "nodejs",
    "node": "nodejs",
    "express.js": "express",
    "expressjs": "express",
    "vue.js": "vue",
    "vuejs": "vue",
    "angular.js": "angular",
    "angularjs": "angular",
    "next.js": "nextjs",
    "nextjs": "nextjs",
    "tf": "tensorflow",
    "aws": "aws",
    "gcp": "google cloud platform",
    "c sharp": "c#",
    "csharp": "c#",
    "cpp": "c++",
    "pg": "postgresql",
    "postgres": "postgresql",
    "mongo": "mongodb",
    "k8s": "kubernetes",
    "docker compose": "docker",
    "sci-kit learn": "scikit-learn",
    "sklearn": "scikit-learn",
    "html5": "html",
    "css3": "css",
    "sql server": "mssql",
    "ms sql": "mssql",
}

# ── Domain Categories ──
DOMAIN_KEYWORDS: dict[str, list[str]] = {
    "Data Science": ["data science", "machine learning", "statistics", "pandas", "numpy", "data mining", "r", "jupyter"],
    "Artificial Intelligence": ["artificial intelligence", "deep learning", "nlp", "neural network", "pytorch", "tensorflow", "llm", "generative ai"],
    "Web Development": ["html", "css", "javascript", "react", "nodejs", "django", "flask", "frontend", "backend", "full-stack"],
    "Software Development": ["java", "c++", "c#", "spring", "algorithms", "data structures", "software engineering"],
    "Cloud Computing": ["aws", "azure", "gcp", "docker", "kubernetes", "cloud", "devops", "terraform"],
    "Cyber Security": ["security", "ethical hacking", "penetration testing", "firewall", "siem", "cryptography"],
    "Data Analytics": ["analytics", "tableau", "power bi", "excel", "sql", "visualization", "business intelligence"],
    "Digital Marketing": ["seo", "content", "social media", "google ads", "marketing", "analytics"],
    "IoT": ["iot", "arduino", "raspberry pi", "sensors", "embedded", "mqtt"],
    "Computer Vision": ["opencv", "image processing", "object detection", "yolo", "computer vision"],
}
