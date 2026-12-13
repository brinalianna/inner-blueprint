
import streamlit as st
from datetime import date, time

st.set_page_config(
    page_title="The Inner Blueprint",
    page_icon="✨",
    layout="centered"
)

st.title("✨ The Inner Blueprint")
st.subheader("Discover Yourself. Understand Your Purpose.")

st.write(
    "Explore your unique astrological blueprint "
    "through self-discovery, personal growth, "
    "natural strengths and life purpose."
)

st.divider()

st.header("Your Birth Information")

with st.form("birth_information"):
    name = st.text_input("Name (optional)")

    birth_date = st.date_input(
        "Date of birth",
        value=date(1990, 1, 1),
        min_value=date(1900, 1, 1),
        max_value=date.today()
    )

    birth_time = st.time_input(
        "Exact time of birth",
        value=time(12, 0)
    )

    birthplace = st.text_input(
        "Birthplace",
        placeholder="City, State, Country"
    )

    house_system = st.selectbox(
        "House system",
        ["Whole Sign", "Placidus"]
    )

    submitted = st.form_submit_button(
        "Discover My Inner Blueprint"
    )

if submitted:
    if not birthplace.strip():
        st.warning("Please enter your birthplace.")
    else:
        st.success("Birth information received!")

        st.header("Your Inner Blueprint")

        st.write("Name:", name or "Not provided")
        st.write("Birth date:", birth_date)
        st.write("Birth time:", birth_time)
        st.write("Birthplace:", birthplace)
        st.write("House system:", house_system)

        st.info(
            "The astrology calculation engine "
            "has not been connected yet."
        )

        st.subheader("Your Blueprint Sections")

        sections = [
            "Core Identity",
            "Emotional World",
            "Outward Personality",
            "Natural Gifts and Talents",
            "Personal Challenges",
            "Love and Relationships",
            "Career and Life Direction",
            "Life Purpose and Personal Growth"
        ]

        for section in sections:
            with st.expander(section):
                st.write(
                    "Personalized interpretation "
                    "coming in a future update."
                )

st.divider()

st.caption(
    "The Inner Blueprint | A journey of self-discovery. "
    "Astrology is a symbolic tool for reflection."
)
