import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import altair as alt

st.title("📊 Result Tracker")
file = st.sidebar.file_uploader("Upload marks CSV", type="csv")
gpa_file = st.sidebar.file_uploader("Upload GPA CSV", type="csv")

demo = st.sidebar.checkbox("Try with sample data")

df = pd.read_csv(file) if file else (pd.read_csv("marks.csv") if demo else None)
g = pd.read_csv(gpa_file) if gpa_file else (pd.read_csv("gpa.csv") if demo else None)

marks_ok = df is not None and {"subject", "marks"}.issubset(df.columns)
gpa_ok = g is not None and {"trimester", "gpa"}.issubset(g.columns)

tab1, tab2, tab3 = st.tabs(["Marks", "Result", "Prediction"])

with tab1:
    st.subheader("Marks")
    if marks_ok:
        st.dataframe(df)
    elif df is not None:
        st.warning("This is not a marks CSV.")
    else:
        st.info("Upload a marks CSV from the sidebar")

    st.subheader("GPA")
    if gpa_ok:
        st.dataframe(g, hide_index=True)
    elif g is not None:
        st.warning("This is not a GPA CSV.")
    else:
        st.info("Upload your GPA CSV from the sidebar")

with tab2:
    if marks_ok:
        average = df["marks"].mean()
        weakest = df.loc[df["marks"].idxmin(), "subject"]
        strongest = df.loc[df["marks"].idxmax(), "subject"]

        col1, col2, col3 = st.columns(3)
        col1.metric("Average", round(average, 2))
        col2.metric("Weakest Subject", weakest)
        col3.metric("Strongest Subject", strongest)

        fig, ax = plt.subplots()
        ax.bar(df["subject"], df["marks"])
        ax.set_ylabel("Marks")
        st.pyplot(fig)
    else:
        st.info("A valid marks CSV is needed")

with tab3:
    if gpa_ok:
        slope, start = np.polyfit(g["trimester"], g["gpa"], 1)
        next_t = g["trimester"].max() + 1
        guess = np.clip(slope * next_t + start, 0, 4)
        st.metric("Estimated next GPA", f"{guess:.2f}")

        chart = alt.Chart(g).mark_line(point=True).encode(
            x=alt.X("trimester:O"),
            y=alt.Y("gpa:Q",
                    scale=alt.Scale(domain=[1, 4]),
                    axis=alt.Axis(values=[1, 2, 3, 4]))
        )
        st.altair_chart(chart)
    else:
        st.info("A valid GPA CSV is needed")