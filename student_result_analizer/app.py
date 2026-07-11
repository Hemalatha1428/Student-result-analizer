import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Student Result Analyzer",
    page_icon="🎓",
    layout="wide"
)

# Load CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("style.css")

st.title("🎓 Student Result Analyzer")

st.sidebar.header("Upload Student File")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("students.csv")

subjects = ["Math","Science","English","Computer","Social"]

df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"]/500*100

def grade(p):
    if p>=90:
        return "A+"
    elif p>=80:
        return "A"
    elif p>=70:
        return "B"
    elif p>=60:
        return "C"
    elif p>=50:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

st.subheader("Student Result Table")

st.dataframe(df,use_container_width=True)

st.divider()

col1,col2,col3,col4=st.columns(4)

col1.metric("Students",len(df))
col2.metric("Highest %",round(df["Percentage"].max(),2))
col3.metric("Average %",round(df["Percentage"].mean(),2))
col4.metric("Lowest %",round(df["Percentage"].min(),2))

st.divider()

st.subheader("Student Details")

student=st.selectbox(
    "Select Student",
    df["Name"]
)

student_df=df[df["Name"]==student]

st.write(student_df)

st.divider()

col1,col2=st.columns(2)

with col1:

    fig=px.bar(
        student_df.melt(
            id_vars=["Name"],
            value_vars=subjects
        ),
        x="variable",
        y="value",
        color="variable",
        title="Subject Marks"
    )

    st.plotly_chart(fig,use_container_width=True)

with col2:

    fig2=px.pie(
        values=student_df[subjects].values.flatten(),
        names=subjects,
        title="Marks Distribution"
    )

    st.plotly_chart(fig2,use_container_width=True)

st.divider()

st.subheader("Overall Percentage")

fig3=px.bar(
    df,
    x="Name",
    y="Percentage",
    color="Grade",
    text="Percentage",
    title="Student Performance"
)

st.plotly_chart(fig3,use_container_width=True)

st.divider()

st.subheader("Grade Distribution")

fig4=px.histogram(
    df,
    x="Grade",
    color="Grade",
    text_auto=True
)

st.plotly_chart(fig4,use_container_width=True)

st.divider()

st.subheader("Top Performers")

top=df.sort_values(
    by="Percentage",
    ascending=False
)

st.dataframe(top.head(5),use_container_width=True)

st.download_button(
    "Download Result",
    df.to_csv(index=False),
    "student_results.csv",
    "text/csv"
)