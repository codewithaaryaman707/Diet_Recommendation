import streamlit as st
from diet_model import estimate_calorie_requirement, generate_diet_plan
from nlp_utils import clean_food_preference
from database import init_db, insert_progress, fetch_progress
import pandas as pd

st.title("🍏 Health Diet Recommendation System")

init_db()

# ------------------------ INPUT FORM -------------------------
st.header("Enter Your Details")

age = st.number_input("Age", 10, 90, 22)
weight = st.number_input("Weight (kg)", 30.0, 200.0, 60.0)
height = st.number_input("Height (cm)", 120.0, 220.0, 170.0)

activity = st.selectbox("Activity Level", ["Low", "Moderate", "High"])
goal = st.selectbox("Your Goal", ["Weight Loss", "Maintain Weight", "Weight Gain"])

food_pref_input = st.text_input("Food Preference (Veg / Non-Veg / Write anything):")
food_pref = clean_food_preference(food_pref_input)

if st.button("Generate Diet Plan"):
    calories = estimate_calorie_requirement(age, weight, height, activity, goal)
    plan = generate_diet_plan(calories, food_pref)

    st.subheader("Recommended Daily Calories")
    st.success(f"{int(calories)} kcal")

    st.subheader("Your Diet Plan")
    for meal in plan:
        st.write(f"🍽 **{meal['meal']}** — {meal['calories']} kcal")

    insert_progress(age, weight, height, goal, calories)
    st.info("Progress saved!")

# ------------------------ PROGRESS DASHBOARD -------------------------
st.header("📊 Progress Dashboard")

records = fetch_progress()
df = pd.DataFrame(records, columns=["ID", "Age", "Weight", "Height", "Goal", "Calories", "Timestamp"])
st.dataframe(df)
