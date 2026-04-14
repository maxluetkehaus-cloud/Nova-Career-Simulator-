# =============================================================================
# data.py — Nova Career Path Simulator
# Core data layer: career paths, courses, activities, and alumni trajectories
# =============================================================================

# -----------------------------------------------------------------------------
# SKILLS
# All skill keys used across the project. Keeping them consistent is important
# so that the logic engine can compare the student's skills to career needs.
# -----------------------------------------------------------------------------

ALL_SKILLS = [
    "analytical",        # Quantitative reasoning, data analysis, modelling
    "technical",         # Excel, Python, SQL, coding tools
    "communication",     # Presentations, writing, public speaking
    "leadership",        # Team management, initiative, project ownership
    "business_strategy", # Business models, frameworks, case reasoning
    "networking",        # Relationship-building, professional presence
    "language",          # Foreign languages spoken (beyond English)
    "international",     # International experience (exchange, work abroad)
]

# -----------------------------------------------------------------------------
# CAREER PATHS
# Each career has:
#   - name: display name
#   - description: short explanation shown to the user
#   - required_skills: dict of skill -> minimum level needed (0–10 scale)
#   - preferred_gpa: minimum GPA that strengthens the profile
#   - top_companies: examples of target employers (for display)
#   - typical_entry_roles: first job titles graduates typically land
# -----------------------------------------------------------------------------

CAREER_PATHS = {
    "consulting": {
        "name": "Management Consulting",
        "description": (
            "Advising organisations on strategy, operations, and transformation. "
            "Highly competitive, structured recruitment, heavy emphasis on case interviews."
        ),
        "required_skills": {
            "analytical":        8,
            "communication":     8,
            "business_strategy": 9,
            "leadership":        6,
            "technical":         4,
            "networking":        6,
            "language":          3,
            "international":     2,
        },
        "preferred_gpa": 16.0,   # Nova SBE 0–20 scale
        "top_companies": [
            "McKinsey & Company", "BCG", "Bain & Company",
            "Deloitte Consulting", "Roland Berger", "Oliver Wyman",
        ],
        "typical_entry_roles": [
            "Business Analyst", "Junior Consultant", "Analyst"
        ],
    },

    "investment_banking": {
        "name": "Private Equity / Investment Banking",
        "description": (
            "Financing, M&A, and capital markets work. Extremely demanding hours, "
            "strong focus on financial modelling, valuation, and deal execution."
        ),
        "required_skills": {
            "analytical":        9,
            "technical":         8,
            "business_strategy": 7,
            "communication":     7,
            "leadership":        5,
            "networking":        7,
            "language":          3,
            "international":     2,
        },
        "preferred_gpa": 17.0,
        "top_companies": [
            "Goldman Sachs", "J.P. Morgan", "Morgan Stanley",
            "Nomura", "BNP Paribas", "Millenium Capital Partners",
        ],
        "typical_entry_roles": [
            "Investment Banking Analyst", "Financial Analyst", "PE Analyst"
        ],
    },

    "tech": {
        "name": "Tech / Product",
        "description": (
            "Product management, data roles, or business roles at technology companies. "
            "Values technical fluency, fast iteration, and user-centric thinking."
        ),
        "required_skills": {
            "analytical":        7,
            "technical":         8,
            "business_strategy": 6,
            "communication":     6,
            "leadership":        5,
            "networking":        4,
            "language":          2,
            "international":     3,
        },
        "preferred_gpa": 14.0,
        "top_companies": [
            "Google", "Meta", "Amazon", "Farfetch",
            "Revolut", "Spotify", "OutSystems",
        ],
        "typical_entry_roles": [
            "Associate Product Manager", "Business Analyst",
            "Data Analyst", "Growth Analyst",
        ],
    },

    "entrepreneurship": {
        "name": "Entrepreneurship",
        "description": (
            "Starting or joining an early-stage venture. Values resilience, "
            "creativity, and the ability to operate across functions with limited resources."
        ),
        "required_skills": {
            "analytical":        6,
            "technical":         5,
            "business_strategy": 8,
            "communication":     7,
            "leadership":        9,
            "networking":        8,
            "language":          2,
            "international":     2,
        },
        "preferred_gpa": 13.0,
        "top_companies": [
            "Own startup", "Seedcamp portfolio", "Lince Capital",
            "Beta-i", "Rocket Internet", "Y Combinator portfolio",
        ],
        "typical_entry_roles": [
            "Co-founder", "Early Employee", "Startup Generalist",
            "Business Development", "Operations Lead",
        ],
    },

    "marketing": {
        "name": "Marketing / Brand",
        "description": (
            "Brand building, digital marketing, and consumer insights. "
            "Combines creativity with data-driven decision making."
        ),
        "required_skills": {
            "analytical":        6,
            "technical":         5,
            "business_strategy": 6,
            "communication":     9,
            "leadership":        5,
            "networking":        6,
            "language":          4,
            "international":     3,
        },
        "preferred_gpa": 13.5,
        "top_companies": [
            "Unilever", "L'Oréal", "P&G", "Nestlé",
            "LVMH", "Publicis", "WPP",
        ],
        "typical_entry_roles": [
            "Brand Assistant", "Marketing Analyst",
            "Digital Marketing Associate", "Junior Brand Manager",
        ],
    },

    "sustainability": {
        "name": "Sustainability / NGO",
        "description": (
            "Working at the intersection of business and social/environmental impact. "
            "Roles span corporate ESG, development finance, policy, and non-profits."
        ),
        "required_skills": {
            "analytical":        6,
            "technical":         4,
            "business_strategy": 6,
            "communication":     8,
            "leadership":        7,
            "networking":        7,
            "language":          5,
            "international":     5,
        },
        "preferred_gpa": 14.0,
        "top_companies": [
            "World Bank", "European Commission", "Deloitte ESG",
            "EDP Renewables", "UN agencies", "Social Finance",
        ],
        "typical_entry_roles": [
            "ESG Analyst", "Development Officer",
            "Programme Associate", "Policy Analyst",
        ],
    },
}

# -----------------------------------------------------------------------------
# COURSES
# Each course has:
#   - name: display name
#   - year: recommended year (1, 2, 3, or "any")
#   - skills_taught: list of skill keys this course develops
#   - career_relevance: list of career keys this course is relevant for
#   - description: one-line description shown to the user
# -----------------------------------------------------------------------------

COURSES = [
    # --- Core quantitative and analytical ---
    {
        "name": "Statistics and Probability",
        "year": 1,
        "skills_taught": ["analytical"],
        "career_relevance": ["consulting", "investment_banking", "tech", "sustainability"],
        "description": "Foundations of statistical reasoning and data interpretation.",
    },
    {
        "name": "Microeconomics",
        "year": 1,
        "skills_taught": ["analytical", "business_strategy"],
        "career_relevance": ["consulting", "investment_banking", "sustainability"],
        "description": "Economic decision-making, markets, and incentive structures.",
    },
    {
        "name": "Financial Accounting",
        "year": 1,
        "skills_taught": ["analytical", "technical"],
        "career_relevance": ["investment_banking", "consulting"],
        "description": "Reading and interpreting financial statements.",
    },
    {
        "name": "Corporate Finance",
        "year": 2,
        "skills_taught": ["analytical", "technical", "business_strategy"],
        "career_relevance": ["investment_banking", "consulting", "entrepreneurship"],
        "description": "Valuation, capital structure, and investment decisions.",
    },
    {
        "name": "Data Analysis with Python",
        "year": 2,
        "skills_taught": ["technical", "analytical"],
        "career_relevance": ["tech", "consulting", "investment_banking", "sustainability"],
        "description": "Hands-on data manipulation, visualisation, and modelling in Python.",
    },
    {
        "name": "Business Analytics",
        "year": 2,
        "skills_taught": ["analytical", "technical", "business_strategy"],
        "career_relevance": ["consulting", "tech", "marketing"],
        "description": "Turning data into business decisions using quantitative methods.",
    },

    # --- Strategy and business ---
    {
        "name": "Strategy",
        "year": 2,
        "skills_taught": ["business_strategy", "analytical"],
        "career_relevance": ["consulting", "entrepreneurship", "marketing", "sustainability"],
        "description": "Competitive dynamics, strategic frameworks, and industry analysis.",
    },
    {
        "name": "Entrepreneurship and Innovation",
        "year": 2,
        "skills_taught": ["business_strategy", "leadership", "networking"],
        "career_relevance": ["entrepreneurship", "tech", "marketing"],
        "description": "Ideation, business model design, and venture building.",
    },
    {
        "name": "Marketing Management",
        "year": 2,
        "skills_taught": ["business_strategy", "communication"],
        "career_relevance": ["marketing", "entrepreneurship", "consulting"],
        "description": "Segmentation, targeting, positioning, and the marketing mix.",
    },
    {
        "name": "Organisational Behaviour",
        "year": 2,
        "skills_taught": ["leadership", "communication"],
        "career_relevance": ["consulting", "entrepreneurship", "marketing", "sustainability"],
        "description": "How people and teams behave in organisations.",
    },

    # --- Technical and finance deep-dives ---
    {
        "name": "Financial Modelling (Excel)",
        "year": 2,
        "skills_taught": ["technical", "analytical"],
        "career_relevance": ["investment_banking", "consulting"],
        "description": "Building integrated three-statement models and scenario analysis.",
    },
    {
        "name": "Investments and Portfolio Management",
        "year": 3,
        "skills_taught": ["analytical", "technical", "business_strategy"],
        "career_relevance": ["investment_banking"],
        "description": "Asset pricing, portfolio construction, and risk management.",
    },
    {
        "name": "Mergers and Acquisitions",
        "year": 3,
        "skills_taught": ["analytical", "business_strategy", "technical"],
        "career_relevance": ["investment_banking", "consulting"],
        "description": "M&A deal process, valuation methods, and due diligence.",
    },
    {
        "name": "Digital Marketing and Analytics",
        "year": 3,
        "skills_taught": ["technical", "communication", "analytical"],
        "career_relevance": ["marketing", "tech", "entrepreneurship"],
        "description": "SEO, paid media, social analytics, and campaign measurement.",
    },
    {
        "name": "Sustainability and Business",
        "year": 2,
        "skills_taught": ["business_strategy", "communication"],
        "career_relevance": ["sustainability", "consulting", "marketing"],
        "description": "ESG frameworks, impact measurement, and responsible business.",
    },
    {
        "name": "International Business",
        "year": 3,
        "skills_taught": ["international", "business_strategy", "networking"],
        "career_relevance": ["consulting", "marketing", "sustainability", "entrepreneurship"],
        "description": "Cross-border strategy, culture, and global market entry.",
    },
    {
        "name": "Leadership and People Management",
        "year": 3,
        "skills_taught": ["leadership", "communication"],
        "career_relevance": ["consulting", "entrepreneurship", "sustainability", "marketing"],
        "description": "Leading teams, feedback culture, and managing performance.",
    },
    {
        "name": "Venture Capital and Startup Finance",
        "year": 3,
        "skills_taught": ["business_strategy", "analytical", "networking"],
        "career_relevance": ["entrepreneurship", "investment_banking", "tech"],
        "description": "How startups are funded, valued, and scaled.",
    },
    {
        "name": "Public Policy and Social Impact",
        "year": 3,
        "skills_taught": ["communication", "analytical", "international"],
        "career_relevance": ["sustainability"],
        "description": "Policy design, stakeholder engagement, and measuring social outcomes.",
    },
]

# -----------------------------------------------------------------------------
# ACTIVITIES AND INTERNSHIPS
# Each activity has:
#   - name: display name
#   - type: "internship", "club", "certification", or "experience"
#   - recommended_year: when to pursue it (1, 2, 3, or "any")
#   - skills_built: skill keys this activity develops
#   - career_relevance: career keys this helps with
#   - description: shown to the user
# -----------------------------------------------------------------------------

ACTIVITIES = [
    # --- Internships ---
    {
        "name": "Summer Internship at a Consulting Firm",
        "type": "internship",
        "recommended_year": 2,
        "skills_built": ["business_strategy", "analytical", "communication"],
        "career_relevance": ["consulting"],
        "description": "Case-based work experience; often leads to a return offer.",
    },
    {
        "name": "Investment Banking Summer Analyst",
        "type": "internship",
        "recommended_year": 2,
        "skills_built": ["technical", "analytical", "networking"],
        "career_relevance": ["investment_banking"],
        "description": "Live deal exposure; builds modelling and execution skills.",
    },
    {
        "name": "Product / Business Internship at a Tech Company",
        "type": "internship",
        "recommended_year": 2,
        "skills_built": ["technical", "analytical", "business_strategy"],
        "career_relevance": ["tech", "entrepreneurship"],
        "description": "Fast-paced environment; exposure to agile product cycles.",
    },
    {
        "name": "Marketing Internship (FMCG or Agency)",
        "type": "internship",
        "recommended_year": 2,
        "skills_built": ["communication", "analytical", "business_strategy"],
        "career_relevance": ["marketing"],
        "description": "Brand campaigns, consumer research, and go-to-market execution.",
    },
    {
        "name": "NGO / Impact Organisation Internship",
        "type": "internship",
        "recommended_year": 2,
        "skills_built": ["communication", "leadership", "international"],
        "career_relevance": ["sustainability"],
        "description": "Field exposure to social/environmental projects.",
    },
    {
        "name": "Startup Internship or Part-time Role",
        "type": "internship",
        "recommended_year": 1,
        "skills_built": ["leadership", "business_strategy", "technical"],
        "career_relevance": ["entrepreneurship", "tech"],
        "description": "Broad exposure across functions; builds ownership mindset.",
    },

    # --- Clubs and extracurriculars ---
    {
        "name": "Nova Consulting Club (NCC)",
        "type": "club",
        "recommended_year": 1,
        "skills_built": ["business_strategy", "analytical", "communication"],
        "career_relevance": ["consulting"],
        "description": "Case prep, workshops, and company presentations.",
    },
    {
        "name": "Nova Investment Club (NIC)",
        "type": "club",
        "recommended_year": 1,
        "skills_built": ["analytical", "technical", "networking"],
        "career_relevance": ["investment_banking"],
        "description": "Equity research, stock pitches, and market analysis.",
    },
    {
        "name": "Nova Finance Society",
        "type": "club",
        "recommended_year": 1,
        "skills_built": ["technical", "networking"],
        "career_relevance": ["investment_banking", "consulting"],
        "description": "Finance industry networking and technical skill-building.",
    },
    {
        "name": "Entrepreneurship Society / NOVA Junior Consulting",
        "type": "club",
        "recommended_year": 1,
        "skills_built": ["leadership", "business_strategy", "networking"],
        "career_relevance": ["entrepreneurship", "consulting"],
        "description": "Real client projects run by students.",
    },
    {
        "name": "Sustainability Club / Impact Hub",
        "type": "club",
        "recommended_year": 1,
        "skills_built": ["leadership", "communication", "networking"],
        "career_relevance": ["sustainability"],
        "description": "Projects and events focused on ESG and social impact.",
    },
    {
        "name": "Marketing Club",
        "type": "club",
        "recommended_year": 1,
        "skills_built": ["communication", "business_strategy"],
        "career_relevance": ["marketing", "entrepreneurship"],
        "description": "Brand competitions, campaigns, and industry talks.",
    },

    # --- Certifications ---
    {
        "name": "CFA Level 1",
        "type": "certification",
        "recommended_year": 3,
        "skills_built": ["analytical", "technical"],
        "career_relevance": ["investment_banking"],
        "description": "Globally recognised finance certification; signals commitment to IB/AM.",
    },
    {
        "name": "Google Data Analytics Certificate",
        "type": "certification",
        "recommended_year": 2,
        "skills_built": ["technical", "analytical"],
        "career_relevance": ["tech", "consulting", "marketing"],
        "description": "Practical data skills: SQL, spreadsheets, visualisation.",
    },
    {
        "name": "DELF/DELE/Goethe Language Certificate",
        "type": "certification",
        "recommended_year": "any",
        "skills_built": ["language", "international"],
        "career_relevance": ["consulting", "marketing", "sustainability"],
        "description": "Formal language certification (French, Spanish, or German).",
    },

    # --- Experiences ---
    {
        "name": "Erasmus / Exchange Semester",
        "type": "experience",
        "recommended_year": 3,
        "skills_built": ["international", "language", "networking"],
        "career_relevance": ["consulting", "sustainability", "marketing", "entrepreneurship"],
        "description": "Builds cultural adaptability and broadens your network internationally.",
    },
    {
        "name": "Case Competition (e.g. L'Oréal Brandstorm, BCG Platinion)",
        "type": "experience",
        "recommended_year": 2,
        "skills_built": ["business_strategy", "communication", "analytical"],
        "career_relevance": ["consulting", "marketing", "entrepreneurship"],
        "description": "National/international competitions; strong CV signal.",
    },
    {
        "name": "Model United Nations (MUN)",
        "type": "experience",
        "recommended_year": 1,
        "skills_built": ["communication", "leadership", "international"],
        "career_relevance": ["sustainability", "consulting"],
        "description": "Develops public speaking, negotiation, and global awareness.",
    },
]

# -----------------------------------------------------------------------------
# ALUMNI TRAJECTORIES
# Based on observed patterns from Nova SBE LinkedIn alumni (anonymised).
# Each entry represents a typical career arc, not a specific person.
# Fields:
#   - career: career key this trajectory belongs to
#   - path: list of roles in order (role, organisation type, years)
#   - gpa_range: typical GPA range observed for this path
#   - key_activities: what activities appeared most in these profiles
# -----------------------------------------------------------------------------

ALUMNI_TRAJECTORIES = [
    # --- Consulting ---
    {
        "career": "consulting",
        "label": "Classic consulting path",
        "path": [
            {"role": "Business Analyst", "org": "Top-3 Consulting Firm", "duration": "2 years"},
            {"role": "MBA", "org": "Top European Business School", "duration": "1–2 years"},
            {"role": "Associate / Consultant", "org": "Same or Tier-2 Firm", "duration": "3+ years"},
        ],
        "gpa_range": (16, 19),
        "key_activities": ["Nova Consulting Club", "Case competitions", "Consulting internship"],
    },
    {
        "career": "consulting",
        "label": "Boutique to industry path",
        "path": [
            {"role": "Analyst", "org": "Boutique Consulting Firm", "duration": "2 years"},
            {"role": "Strategy Analyst", "org": "Corporate (Banking or FMCG)", "duration": "2–3 years"},
            {"role": "Strategy Manager", "org": "Same Corporate", "duration": "3+ years"},
        ],
        "gpa_range": (14, 17),
        "key_activities": ["Entrepreneurship society", "Consulting internship", "Erasmus"],
    },

    # --- Investment Banking ---
    {
        "career": "investment_banking",
        "label": "Investment banking fast track",
        "path": [
            {"role": "IB Summer Analyst", "org": "Bulge Bracket Bank", "duration": "3 months"},
            {"role": "Investment Banking Analyst", "org": "Same Bank", "duration": "2–3 years"},
            {"role": "Associate", "org": "Same or PE Fund", "duration": "3+ years"},
        ],
        "gpa_range": (17, 20),
        "key_activities": ["Nova Investment Club", "CFA Level 1", "IB internship"],
    },
    {
        "career": "investment_banking",
        "label": "PE via IB route",
        "path": [
            {"role": "Financial Analyst", "org": "Mid-market Bank", "duration": "2 years"},
            {"role": "PE Analyst", "org": "Growth Equity Fund", "duration": "2 years"},
            {"role": "Senior Associate", "org": "Same Fund", "duration": "3+ years"},
        ],
        "gpa_range": (15, 18),
        "key_activities": ["Financial modelling courses", "Nova Finance Society", "IB internship"],
    },

    # --- Tech ---
    {
        "career": "tech",
        "label": "Product management route",
        "path": [
            {"role": "Business Analyst", "org": "Tech Scale-up", "duration": "1–2 years"},
            {"role": "Associate Product Manager", "org": "Mid-size Tech Company", "duration": "2 years"},
            {"role": "Product Manager", "org": "Same or Larger Company", "duration": "3+ years"},
        ],
        "gpa_range": (14, 17),
        "key_activities": ["Startup internship", "Python / data courses", "Tech club or hackathon"],
    },
    {
        "career": "tech",
        "label": "Data and analytics route",
        "path": [
            {"role": "Data Analyst Intern", "org": "Tech or Consulting Company", "duration": "6 months"},
            {"role": "Data Analyst", "org": "Tech Company or Scale-up", "duration": "2 years"},
            {"role": "Senior Analyst / Data Scientist", "org": "Same or FAANG", "duration": "3+ years"},
        ],
        "gpa_range": (14, 18),
        "key_activities": ["Python certificate", "Business analytics course", "Hackathons"],
    },

    # --- Entrepreneurship ---
    {
        "career": "entrepreneurship",
        "label": "Startup founder path",
        "path": [
            {"role": "Early Employee / Generalist", "org": "Seed-stage Startup", "duration": "1–2 years"},
            {"role": "Co-founder / Operator", "org": "Own Venture", "duration": "Ongoing"},
        ],
        "gpa_range": (12, 16),
        "key_activities": ["Entrepreneurship society", "Startup internship", "Case competitions"],
    },
    {
        "career": "entrepreneurship",
        "label": "Consulting then founder",
        "path": [
            {"role": "Analyst", "org": "Consulting or Strategy Role", "duration": "2–3 years"},
            {"role": "Co-founder / CEO", "org": "Own Venture (often B2B SaaS)", "duration": "Ongoing"},
        ],
        "gpa_range": (14, 17),
        "key_activities": ["Consulting club", "Entrepreneurship society", "Case competitions"],
    },

    # --- Marketing ---
    {
        "career": "marketing",
        "label": "FMCG brand management",
        "path": [
            {"role": "Brand Assistant", "org": "FMCG Company (e.g. Unilever, P&G)", "duration": "1–2 years"},
            {"role": "Assistant Brand Manager", "org": "Same Company", "duration": "2 years"},
            {"role": "Brand Manager", "org": "Same or Competitor", "duration": "3+ years"},
        ],
        "gpa_range": (14, 17),
        "key_activities": ["Marketing internship", "L'Oréal Brandstorm", "Marketing club"],
    },
    {
        "career": "marketing",
        "label": "Digital marketing route",
        "path": [
            {"role": "Digital Marketing Intern", "org": "Agency or Tech Company", "duration": "6 months"},
            {"role": "Digital Marketing Analyst", "org": "Agency or Brand", "duration": "2 years"},
            {"role": "Marketing Manager (Digital)", "org": "Brand or Scale-up", "duration": "3+ years"},
        ],
        "gpa_range": (12, 16),
        "key_activities": ["Digital marketing course", "Marketing club", "Startup experience"],
    },

    # --- Sustainability ---
    {
        "career": "sustainability",
        "label": "ESG analyst route",
        "path": [
            {"role": "ESG Research Intern", "org": "Asset Manager or Rating Agency", "duration": "6 months"},
            {"role": "ESG Analyst", "org": "Bank or Fund", "duration": "2–3 years"},
            {"role": "Senior ESG Analyst / Manager", "org": "Same or Consultancy", "duration": "3+ years"},
        ],
        "gpa_range": (14, 18),
        "key_activities": ["Sustainability club", "NGO internship", "Erasmus"],
    },
    {
        "career": "sustainability",
        "label": "International development route",
        "path": [
            {"role": "Programme Associate", "org": "NGO or UN Agency", "duration": "1–2 years"},
            {"role": "Project Officer", "org": "Development Finance Institution", "duration": "2–3 years"},
            {"role": "Senior Officer / Team Lead", "org": "Same or Policy Body", "duration": "3+ years"},
        ],
        "gpa_range": (13, 17),
        "key_activities": ["MUN", "NGO internship", "Language certifications", "Erasmus"],
    },
]
