# score.py — Nova Career Path Simulator
# Calculates the Readiness Score and Skill Gaps

from data import CAREER_PATHS


def compute_score(profile, career_key):
    """
    Compares the student's skills with the
    requirements of the chosen career path.

    Input:
        profile     -> dict with 'skills' and 'gpa'
        career_key  -> e.g. 'consulting' or 'tech'

    Output:
        dict with readiness_pct, gaps, gpa_ok
    """
    career   = CAREER_PATHS[career_key]
    required = career["required_skills"]
    student  = profile["skills"]

    total_required = 0
    total_met      = 0
    gaps           = []

    for skill, needed in required.items():
        has = student.get(skill, 0)
        total_required += needed
        total_met      += min(has, needed)

        if has < needed:
            gaps.append({
                "skill"  : skill,
                "has"    : has,
                "needed" : needed,
                "missing": needed - has,
            })

    readiness_pct = round((total_met / total_required) * 100)
    gpa_ok        = profile["gpa"] >= career["preferred_gpa"]

    return {
        "readiness_pct": readiness_pct,
        "gaps"         : sorted(gaps, key=lambda x: x["missing"], reverse=True),
        "gpa_ok"       : gpa_ok,
    }

# ------------------------------------------------
# TEST — only runs when you start score.py directly
# ------------------------------------------------
if __name__ == "__main__":

    test_profile = {
        "gpa": 15.5,
        "skills": {
            "analytical"       : 6,
            "technical"        : 4,
            "communication"    : 7,
            "leadership"       : 5,
            "business_strategy": 6,
            "networking"       : 4,
            "language"         : 3,
            "international"    : 1,
        }
    }

    result = compute_score(test_profile, "consulting")

    print(f"Readiness Score : {result['readiness_pct']}%")
    print(f"GPA sufficient  : {result['gpa_ok']}")
    print("\nSkill Gaps:")
    for g in result["gaps"]:
        print(f"  {g['skill']}: {g['has']}/{g['needed']} — {g['missing']} missing")
  