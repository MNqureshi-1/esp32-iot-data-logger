import streamlit as st
import pandas as pd

st.title("📡 IoT Distance Monitoring System")

try:
    df = pd.read_csv("dataLog.csv")

    st.line_chart(df["distance"])

    st.subheader("Latest Data")
    st.write(df.tail())

except:
    st.write("No data yet...")