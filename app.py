"""CIS 211 Project #1: AI-assisted portfolio."""
import streamlit as st
import pandas as pd
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="Learning Portfolio", layout="centered")


def home_page():
    st.title("Learning Portfolio")
    st.caption("Student demonstration. Fictional persona used for public display.")

    # 60-100 word introduction
    st.write(
        "Welcome to my CIS 211 Learning Portfolio. I am Nicholas Woods, a business and "
        "information systems student exploring how Python and Streamlit can turn simple "
        "calculations into clear, interactive web tools. Throughout this course, I have "
        "practiced breaking problems into small functions, working with dictionaries and "
        "loops, and building user-friendly interfaces that update automatically. This "
        "portfolio showcases two earlier course labs alongside a fictional campus event "
        "budget planner designed to demonstrate clean logic, live calculations, and simple "
        "visualizations without storing any personal data."
    )

    st.subheader("Key Skills")
    skills = [
        "Python functions and dictionaries",
        "Interactive Streamlit interfaces",
        "Basic unit testing with unittest",
        "Data formatting and budget modeling",
    ]
    for skill in skills:
        st.write(f"- {skill}")

    st.subheader("Profile Snapshot")
    profile = {
        "Alias": "Alex Rivera",
        "Focus": "Business & Information Systems",
        "Current Course": "CIS 211",
    }
    for label, value in profile.items():
        st.write(f"**{label}:** {value}")


def coursework_page():
    st.title("Coursework Showcase")

    st.subheader("Lab 1: Python Fundamentals Practice")
    st.write(
        "The purpose of this lab was to build confidence with core Python syntax and "
        "basic program flow. I practiced using variables, conditional statements, and "
        "simple loops to process input values and produce clear text output. From this "
        "assignment, I learned how breaking a problem into small, predictable steps makes "
        "debugging much faster and easier to understand."
    )

    st.subheader("Lab 2: Data Structures and Functions")
    st.write(
        "This lab focused on organizing related values inside Python lists and "
        "dictionaries and passing them into reusable functions. Using dictionaries helped "
        "me look up values by key instead of repeating hard-coded numbers in multiple "
        "places. Through this lab, I learned how returning values from functions keeps "
        "calculation logic clean and separate from how results are displayed."
    )


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional estimate only. No bookings, payments, or records are saved by this app.")

    # Input controls with bounded valid ranges from PROJECT_SPEC.md
    attendees = st.number_input("Number of attendees", min_value=1, max_value=200, value=25, step=1)
    package = st.selectbox("Refreshment package", list(REFRESHMENT_PRICES.keys()))
    room = st.selectbox("Room selection", list(ROOM_FEES.keys()))
    budget = st.number_input(
        "Total budget ($)",
        min_value=0.00,
        max_value=2000.00,
        value=150.00,
        step=0.01,
        format="%.2f",
    )
    show_chart = st.checkbox("Show cost breakdown chart", value=True)

    # Call calculation functions directly so results update live without a button
    costs = calculate_event_cost(attendees, package, room)
    remaining = budget_balance(budget, costs["total"])

    st.subheader("Cost Summary")
    st.write(f"**Subtotal:** ${costs['subtotal']:.2f}")
    st.write(f"**Discount (10% for 50+ attendees):** -${costs['discount']:.2f}")
    st.write(f"**Room fee:** ${costs['room_fee']:.2f}")
    st.write(f"**Total cost:** ${costs['total']:.2f}")
    st.write(f"**Remaining budget:** ${remaining:.2f}")

    # Status uses clear text, not color alone
    if remaining >= 0:
        st.success("Status: Within budget")
    else:
        st.error("Status: Over budget")

    # Table and optional chart contain only the two actual cost components
    refreshments_after_discount = round(costs["subtotal"] - costs["discount"], 2)
    breakdown_df = pd.DataFrame({
        "Component": ["Refreshments (after discount)", "Room fee"],
        "Cost ($)": [refreshments_after_discount, costs["room_fee"]],
    })

    st.subheader("Cost Breakdown")
    st.table(breakdown_df)

    if show_chart:
        st.bar_chart(breakdown_df.set_index("Component"))


nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
