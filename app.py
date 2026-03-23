import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Fitness Tracker", layout="wide")

# ---------------------------
# Function to calculate calories
# ---------------------------

def calculate_calories(steps, workout, sleep):
    calories = (steps * 0.04) + (workout * 5) - (sleep * 2)
    return round(calories,2)

# ---------------------------
# Session State
# ---------------------------

if "page" not in st.session_state:
    st.session_state.page = 1

if "data" not in st.session_state:
    st.session_state.data = None


# ===========================
# PAGE 1 : USER INPUT
# ===========================

if st.session_state.page == 1:

    st.title("🏃 Fitness & Health Tracker")

    st.write("Enter your daily fitness details")

    n = st.number_input("Number of Days", min_value=1, step=1)

    dates=[]
    steps=[]
    workout=[]
    sleep=[]
    calories=[]

    for i in range(int(n)):

        st.subheader(f"Day {i+1}")

        day = st.text_input(f"Day Name {i+1}")
        step = st.number_input(f"Steps Walked {i+1}", min_value=0)
        work = st.number_input(f"Workout Time (minutes) {i+1}", min_value=0)
        slp = st.number_input(f"Sleep Hours {i+1}", min_value=0.0)

        cal = calculate_calories(step, work, slp)

        st.success(f"Estimated Calories Burned: {cal}")

        dates.append(day)
        steps.append(step)
        workout.append(work)
        sleep.append(slp)
        calories.append(cal)

    if st.button("Generate Graphs & Charts ➜"):

        fitness = pd.DataFrame({
            "Day":dates,
            "Steps":steps,
            "Workout_Time":workout,
            "Sleep_Hours":sleep,
            "Calories_Burned":calories
        })

        st.session_state.data = fitness
        st.session_state.page = 2
        st.rerun()


# ===========================
# PAGE 2 : VISUALIZATIONS
# ===========================

if st.session_state.page == 2:

    st.title("📊 Fitness Analytics Dashboard")

    fitness = st.session_state.data

    st.dataframe(fitness)

    col1,col2,col3 = st.columns(3)

    col1.metric("Total Steps", fitness["Steps"].sum())
    col2.metric("Total Calories", round(fitness["Calories_Burned"].sum(),2))
    col3.metric("Average Sleep", round(fitness["Sleep_Hours"].mean(),2))


    st.subheader("Daily Steps Count")

    fig1,ax1 = plt.subplots()
    ax1.plot(fitness["Day"], fitness["Steps"], marker='o')
    ax1.set_xlabel("Day")
    ax1.set_ylabel("Steps")
    st.pyplot(fig1)


    st.subheader("Calories Burned Per Day")

    fig2,ax2 = plt.subplots()
    ax2.bar(fitness["Day"], fitness["Calories_Burned"])
    ax2.set_xlabel("Day")
    ax2.set_ylabel("Calories")
    st.pyplot(fig2)


    st.subheader("Workout Distribution")

    fig3,ax3 = plt.subplots()
    ax3.pie(fitness["Workout_Time"], labels=fitness["Day"], autopct='%1.1f%%')
    st.pyplot(fig3)


    st.subheader("Fitness Heatmap")

    fig4,ax4 = plt.subplots()
    sns.heatmap(fitness.drop("Day",axis=1), annot=True, cmap="coolwarm", ax=ax4)
    st.pyplot(fig4)


    st.subheader("Steps vs Calories")

    fig5,ax5 = plt.subplots()
    ax5.scatter(fitness["Steps"], fitness["Calories_Burned"])
    ax5.set_xlabel("Steps")
    ax5.set_ylabel("Calories")
    st.pyplot(fig5)


    if st.button("⬅ Back to Data Entry"):
        st.session_state.page = 1
        st.rerun()