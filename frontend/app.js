/**
 * AI Smart Internship Matching Engine — Frontend Logic
 */

// ── DOM Elements ──
const uploadZone = document.getElementById('uploadZone');
const fileInput = document.getElementById('fileInput');
const jsonInput = document.getElementById('jsonInput');
const matchBtn = document.getElementById('matchBtn');
const sampleBtn = document.getElementById('sampleBtn');
const clearBtn = document.getElementById('clearBtn');
const resetBtn = document.getElementById('retryBtn');
const retryBtn = document.getElementById('retryBtn');

const heroSection = document.getElementById('heroSection');
const uploadSection = document.getElementById('uploadSection');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const errorSection = document.getElementById('errorSection');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');

let resumeData = null;

// ── File Upload Handling ──
uploadZone.addEventListener('click', () => fileInput.click());

uploadZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadZone.classList.add('drag-over');
});

uploadZone.addEventListener('dragleave', () => {
    uploadZone.classList.remove('drag-over');
});

uploadZone.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadZone.classList.remove('drag-over');
    const file = e.dataTransfer.files[0];
    if (file) handleFile(file);
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files[0]) handleFile(e.target.files[0]);
});

function handleFile(file) {
    if (!file.name.endsWith('.json')) {
        showError('Invalid File', 'Please upload a .json file.');
        return;
    }
    const reader = new FileReader();
    reader.onload = (e) => {
        try {
            resumeData = JSON.parse(e.target.result);
            jsonInput.value = JSON.stringify(resumeData, null, 2);
            fileName.textContent = file.name;
            fileInfo.style.display = 'flex';
            matchBtn.disabled = false;
        } catch (err) {
            showError('Invalid JSON', 'The file does not contain valid JSON.');
        }
    };
    reader.readAsText(file);
}

// ── JSON Paste Handling ──
jsonInput.addEventListener('input', () => {
    const val = jsonInput.value.trim();
    if (val) {
        try {
            resumeData = JSON.parse(val);
            matchBtn.disabled = false;
            fileInfo.style.display = 'none';
        } catch {
            matchBtn.disabled = true;
            resumeData = null;
        }
    } else {
        matchBtn.disabled = true;
        resumeData = null;
    }
});

// ── Clear ──
clearBtn.addEventListener('click', () => {
    resumeData = null;
    jsonInput.value = '';
    fileInput.value = '';
    fileInfo.style.display = 'none';
    matchBtn.disabled = true;
});

// ── Reset ──
document.getElementById('resetBtn')?.addEventListener('click', () => {
    resumeData = null;
    jsonInput.value = '';
    fileInput.value = '';
    fileInfo.style.display = 'none';
    matchBtn.disabled = true;
    showSection('upload');
});

retryBtn?.addEventListener('click', () => showSection('upload'));

// ── Load Sample Resume ──
sampleBtn.addEventListener('click', async () => {
    sampleBtn.textContent = 'Loading...';
    sampleBtn.disabled = true;
    try {
        // Try to load sample file
        const res = await fetch('/static/sample_resume.json');
        if (res.ok) {
            resumeData = await res.json();
        } else {
            // Use embedded sample
            resumeData = getSampleResume();
        }
        jsonInput.value = JSON.stringify(resumeData, null, 2);
        matchBtn.disabled = false;
        fileName.textContent = 'sample_resume.json';
        fileInfo.style.display = 'flex';
    } catch {
        resumeData = getSampleResume();
        jsonInput.value = JSON.stringify(resumeData, null, 2);
        matchBtn.disabled = false;
    }
    sampleBtn.textContent = 'Load Sample Resume';
    sampleBtn.disabled = false;
});

// ── Match Button ──
matchBtn.addEventListener('click', () => {
    if (!resumeData) return;
    performMatching();
});

// ── Section Management ──
function showSection(section) {
    heroSection.style.display = section === 'upload' ? 'block' : 'none';
    uploadSection.style.display = section === 'upload' ? 'block' : 'none';
    loadingSection.style.display = section === 'loading' ? 'block' : 'none';
    resultsSection.style.display = section === 'results' ? 'block' : 'none';
    errorSection.style.display = section === 'error' ? 'block' : 'none';
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// ── Loading Animation ──
function animateLoading() {
    const steps = ['step1', 'step2', 'step3', 'step4'];
    let i = 0;
    return setInterval(() => {
        if (i > 0) {
            document.getElementById(steps[i - 1]).classList.remove('active');
            document.getElementById(steps[i - 1]).classList.add('done');
        }
        if (i < steps.length) {
            document.getElementById(steps[i]).classList.add('active');
            i++;
        }
    }, 800);
}

// ── Perform Matching ──
async function performMatching() {
    showSection('loading');

    // Reset step animations
    document.querySelectorAll('.step').forEach(s => {
        s.classList.remove('active', 'done');
    });
    const loadingInterval = animateLoading();

    try {
        const response = await fetch('/api/match-internships', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(resumeData),
        });

        clearInterval(loadingInterval);

        if (!response.ok) {
            const err = await response.json();
            const detail = err.detail;
            if (typeof detail === 'object' && detail.validation_errors) {
                throw new Error(detail.validation_errors.join('\n'));
            }
            throw new Error(detail || 'Matching failed');
        }

        const data = await response.json();
        renderResults(data);
    } catch (err) {
        clearInterval(loadingInterval);
        showError('Matching Failed', err.message);
    }
}

// ── Render Results ──
function renderResults(data) {
    const { candidate, recommended_internships, total_internships_analyzed, gemini_used, message } = data;

    // Candidate Card
    document.getElementById('candidateAvatar').textContent = candidate.name.charAt(0).toUpperCase();
    document.getElementById('candidateName').textContent = candidate.name;
    document.getElementById('candidateLocation').textContent = `📍 ${candidate.location || 'Not specified'}`;
    document.getElementById('candidateCGPA').textContent = `📊 CGPA: ${candidate.cgpa}`;
    document.getElementById('candidateDomain').textContent = `🎯 ${candidate.domain_interest}`;

    const geminiTag = document.getElementById('geminiTag');
    geminiTag.style.display = gemini_used ? 'block' : 'none';

    // Skills
    const skillsContainer = document.getElementById('candidateSkills');
    skillsContainer.innerHTML = candidate.skills.slice(0, 20).map(s =>
        `<span class="skill-tag">${escapeHtml(s)}</span>`
    ).join('');
    if (candidate.skills.length > 20) {
        skillsContainer.innerHTML += `<span class="skill-tag">+${candidate.skills.length - 20} more</span>`;
    }

    // Summary
    document.getElementById('resultsSummary').textContent =
        `${message} • Analyzed ${total_internships_analyzed} internships • Showing top ${recommended_internships.length} matches`;

    // Match Cards
    const grid = document.getElementById('matchesGrid');
    grid.innerHTML = recommended_internships.map((match, i) => renderMatchCard(match, i)).join('');

    // Animate score bars
    setTimeout(() => {
        document.querySelectorAll('.breakdown-fill').forEach(bar => {
            bar.style.width = bar.dataset.width;
        });
    }, 100);

    showSection('results');
}

// ── Render Single Match Card ──
function renderMatchCard(match, index) {
    const rankClass = index === 0 ? 'rank-1' : index === 1 ? 'rank-2' : index === 2 ? 'rank-3' : 'rank-default';
    const scorePercent = Math.round(match.final_score * 100);
    const displayScore = match.ai_score !== null && match.ai_score !== undefined ? match.ai_score : scorePercent;

    return `
    <div class="match-card" style="animation-delay: ${index * 0.1}s">
        <div class="match-top">
            <div class="match-rank ${rankClass}">#${index + 1}</div>
            <div class="match-info">
                <div class="match-company">${escapeHtml(match.company_name)}</div>
                <span class="match-domain-tag">${escapeHtml(match.domain)}</span>
                <div class="match-meta">
                    <span>📍 ${escapeHtml(match.location)} (${escapeHtml(match.mode)})</span>
                    <span>⏱ ${match.duration_months} months</span>
                    <span>💰 ₹${match.stipend.toLocaleString()}/mo</span>
                    <span>🎓 Min CGPA: ${match.min_cgpa}</span>
                    <span>👥 ${match.capacity} seats</span>
                </div>
            </div>
            <div class="match-score-circle">
                <span class="score-value">${Math.round(displayScore)}${match.ai_score !== null && match.ai_score !== undefined ? '' : '%'}</span>
                <span class="score-label">${match.ai_score !== null && match.ai_score !== undefined ? 'AI Score' : 'Match'}</span>
            </div>
        </div>

        <div class="score-breakdown">
            <div class="breakdown-item">
                <div class="breakdown-label">
                    <span>Skill Match</span>
                    <span>${match.skill_match_pct}%</span>
                </div>
                <div class="breakdown-bar">
                    <div class="breakdown-fill skill" data-width="${match.skill_match_pct}%" style="width: 0"></div>
                </div>
            </div>
            <div class="breakdown-item">
                <div class="breakdown-label">
                    <span>Location</span>
                    <span>${Math.round(match.location_match * 100)}%</span>
                </div>
                <div class="breakdown-bar">
                    <div class="breakdown-fill location" data-width="${match.location_match * 100}%" style="width: 0"></div>
                </div>
            </div>
            <div class="breakdown-item">
                <div class="breakdown-label">
                    <span>CGPA</span>
                    <span>${Math.round(match.cgpa_score * 100)}%</span>
                </div>
                <div class="breakdown-bar">
                    <div class="breakdown-fill cgpa" data-width="${match.cgpa_score * 100}%" style="width: 0"></div>
                </div>
            </div>
        </div>

        <div class="match-skills">
            ${match.matched_skills.map(s => `<span class="match-skill matched">✓ ${escapeHtml(s)}</span>`).join('')}
            ${match.missing_skills.map(s => `<span class="match-skill missing">✗ ${escapeHtml(s)}</span>`).join('')}
        </div>

        ${match.ai_explanation ? `<div class="ai-explanation">${escapeHtml(match.ai_explanation)}</div>` : ''}
    </div>`;
}

// ── Show Error ──
function showError(title, message) {
    document.getElementById('errorTitle').textContent = title;
    document.getElementById('errorMessage').textContent = message;
    showSection('error');
}

// ── Utility ──
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// ── Sample Resume (embedded fallback) ──
function getSampleResume() {
    return {
        "basics": {
            "name": "Sample Candidate",
            "headline": "AI Developer & Full-Stack Engineer",
            "email": "sample@example.com",
            "phone": "+91-9999999999",
            "location": "Chennai"
        },
        "sections": {
            "skills": {
                "title": "Skills",
                "items": [
                    {
                        "name": "Technical Skills",
                        "keywords": ["Python", "JavaScript", "Machine Learning", "TensorFlow", "React", "HTML", "CSS", "Django", "SQL", "Deep Learning", "NLP", "AWS"]
                    }
                ]
            },
            "education": {
                "title": "Education",
                "items": [
                    {
                        "school": "Sample Engineering College",
                        "degree": "B.Tech",
                        "area": "Computer Science",
                        "grade": "7.5",
                        "period": "2022-2026"
                    }
                ]
            },
            "experience": {
                "title": "Experience",
                "items": [
                    {
                        "company": "Tech Startup",
                        "position": "Python Developer Intern",
                        "period": "Jan 2025 - Mar 2025",
                        "description": "Built ML models and web applications using Python and Django."
                    }
                ]
            },
            "projects": {
                "title": "Projects",
                "items": [
                    {
                        "name": "AI Chatbot",
                        "description": "Built an AI chatbot using Python, TensorFlow, and NLP techniques."
                    }
                ]
            }
        }
    };
}

// ── Init: Fetch Health ──
(async () => {
    try {
        const res = await fetch('/api/health');
        const health = await res.json();
        document.getElementById('statInternships').textContent = health.internship_count || '100';
        document.getElementById('statusText').textContent =
            health.gemini_available ? 'AI Engine Active' : 'Rule-Based Mode';
    } catch {
        document.getElementById('statusText').textContent = 'Connecting...';
    }
})();
