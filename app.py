import streamlit as st
import subprocess
import os
import pandas as pd

st.set_page_config(page_title="Real Estate Market Intelligence", layout="wide")

st.title("Machine Learning Based Buyer Segmentation")
st.subheader("Investment Profiling for Real Estate Market Intelligence")

st.write("""
This system uses K-Means clustering to group similar real-estate buyers
and recommends an investment strategy for every buyer segment.
""")

if st.button("Run Buyer Segmentation Model"):
    subprocess.run(["python", "buyer_segmentation.py"])

    st.success("Buyer segmentation model completed successfully.")

    if os.path.exists("buyer_segmentation_results.csv"):
        data = pd.read_csv("buyer_segmentation_results.csv")

        st.subheader("Buyer Segmentation Results")
        st.dataframe(data, use_container_width=True)

        st.subheader("Investment Profile Summary")
        summary = data.groupby("Investment_Profile").size().reset_index(name="Total Buyers")
        st.bar_chart(summary.set_index("Investment_Profile"))

    if os.path.exists("buyer_segment_chart.png"):
        st.subheader("Buyer Segment Chart")
        st.image("buyer_segment_chart.png")