import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("metadata.readme", low_memory=False)

df = load_data()
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

st.title("CORD-19 Data Explorer ")
st.write("Explore COVID-19 research metadata interactively")

# Year filter
years = st.slider("Select Year Range:", 2015, 2025, (2019, 2021))
filtered = df[(df['year'] >= years[0]) & (df['year'] <= years[1])]

st.write(f"Showing {len(filtered)} papers between {years[0]} and {years[1]}")

# Plot publications
year_counts = filtered['year'].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color="teal")
ax.set_title("Publications by Year")
st.pyplot(fig)

# Show sample
st.subheader("Sample Data")
st.write(filtered[['title','journal','publish_time']].head())
