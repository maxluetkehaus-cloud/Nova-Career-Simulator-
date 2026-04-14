# logic.py — Nova Career Path Simulator
# Filters and returns personalised course + activity recommendations

from data import COURSES, ACTIVITIES, ALUMNI_TRAJECTORIES


def get_recommendations(profile, career_key):
    """
    Returns recommended courses, activities, and alumni trajectory.

    Input:
        profile    -> dict with 'skills', 'gpa', 'year'
        career_key -> e.g. 'consulting' or 'tech'

    Output:
        dict with courses, activities, alumni
    """

    # --- Courses ---
    recommended_courses = []
    for course in COURSES:
        if career_key in course["career_relevance"]:
            recommended_courses.append(course)

    # --- Activities ---
    recommended_activities = []
    for activity in ACTIVITIES:
        if career_key in activity["career_relevance"]:
            recommended_activities.append(activity)

    # --- Alumni trajectories ---
    alumni = [
        a for a in ALUMNI_TRAJECTORIES
        if a["career"] == career_key
    ]

    return {
        "courses"   : recommended_courses[:5],  # top 5
        "activities": recommended_activities[:5],
        "alumni"    : alumni,
    }


# ------------------------------------------------
# TEST
# ------------------------------------------------
if __name__ == "__main__":

    test_profile = {
        "gpa": 15.5,
        "year": 2,
        "skills": {}
    }

    result = get_recommendations(test_profile, "consulting")

    print("Recommended Courses:")
    for c in result["courses"]:
        print(f"  - {c['name']}")

    print("\nRecommended Activities:")
    for a in result["activities"]:
        print(f"  - {a['name']}")

    print("\nAlumni Trajectories:")
    for a in result["alumni"]:
        print(f"  - {a['label']}")