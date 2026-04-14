# interface.py — Nova Career Path Simulator
# Streamlit web app — brings everything together

import streamlit as st
import plotly.express as px
import pandas as pd
from score import compute_score
from logic import get_recommendations
from data import CAREER_PATHS

# --- Page config ---
st.set_page_config(page_title="Nova Career Simulator", page_icon="🎓", layout="wide")

st.title("🎓 Nova Career Path Simulator")
st.markdown("Find out how ready you are for your target career — and what to do next.")

st.divider()

# --- Sidebar: Student inputs ---
st.sidebar.header("Your Profile")

career_key = st.sidebar.selectbox(
    "Target career",
    options=list(CAREER_PATHS.keys()),
    format_func=lambda k: CAREER_PATHS[k]["name"]
)

gpa = st.sidebar.slider("Your GPA (0–20)", 0.0, 20.0, 14.0, step=0.5)

st.sidebar.markdown("**Rate your skills (0–10)**")
skills = {
    "analytical"       : st.sidebar.slider("Analytical",        0, 10, 5),
    "technical"        : st.sidebar.slider("Technical",         0, 10, 5),
    "communication"    : st.sidebar.slider("Communication",     0, 10, 5),
    "leadership"       : st.sidebar.slider("Leadership",        0, 10, 5),
    "business_strategy": st.sidebar.slider("Business Strategy", 0, 10, 5),
    "networking"       : st.sidebar.slider("Networking",        0, 10, 5),
    "language"         : st.sidebar.slider("Languages",         0, 10, 3),
    "international"    : st.sidebar.slider("International Exp", 0, 10, 2),
}

profile = {"gpa": gpa, "skills": skills}

# --- Compute results ---
score_result = compute_score(profile, career_key)
rec_result   = get_recommendations(profile, career_key)

# --- Results: top row ---
col1, col2, col3 = st.columns(3)

col1.metric("Career Readiness", f"{score_result['readiness_pct']}%")
col2.metric("GPA Status", "✅ Sufficient" if score_result["gpa_ok"] else "❌ Below target")
col3.metric("Skill Gaps", len(score_result["gaps"]))

st.divider()

# --- Skill gaps ---
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Skill Gap Analysis")

    career_data = CAREER_PATHS[career_key]
    skill_labels = [s.replace("_", " ").title() for s in skills]
    df_radar = pd.DataFrame({
        "Skill":    skill_labels,
        "You":      list(skills.values()),
        "Required": [career_data["required_skills"].get(s, 0) for s in skills],
    })
    fig = px.line_polar(
        df_radar.melt(id_vars="Skill", var_name="Type", value_name="Level"),
        r="Level", theta="Skill", color="Type",
        line_close=True, range_r=[0, 10],
        color_discrete_map={"You": "#4C9BE8", "Required": "#E8734C"},
    )
    fig.update_layout(margin=dict(t=40, b=20, l=20, r=20))
    st.plotly_chart(fig, use_container_width=True)

    for gap in score_result["gaps"]:
        st.caption(
            f"**{gap['skill'].replace('_', ' ').title()}**: "
            f"have {gap['has']} — need {gap['needed']} ({gap['missing']} missing)"
        )

with col_right:
    st.subheader("Recommended Courses")
    for course in rec_result["courses"]:
        st.markdown(f"📚 **{course['name']}**")
        st.caption(course["description"])

st.divider()

# --- Activities & Alumni ---
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Recommended Activities")
    for act in rec_result["activities"]:
        st.markdown(f"🎯 **{act['name']}**")
        st.caption(act["description"])

with col_b:
    st.subheader("Typical Alumni Path")
    for alum in rec_result["alumni"]:
        with st.expander(alum["label"]):
            for step in alum["path"]:
                st.markdown(f"→ **{step['role']}** at {step['org']} _{step['duration']}_")