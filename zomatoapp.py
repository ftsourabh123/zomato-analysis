import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sb

st.title("Zomato Restaurant Cost Analysis")

# Load dataset
df = pd.read_csv("Datasets/zomato.csv")

# Drop columns
df = df.drop(['url','address','phone','rest_type','dish_liked',
              'cuisines','menu_item','listed_in(type)','listed_in(city)'], axis=1)

# Rename column
df = df.rename(columns={'approx_cost(for two people)': 'approx_cost'})

# Fill NA
df = df.fillna(0)

# Clean approx_cost
df.approx_cost = df.approx_cost.replace('[,]', '', regex=True).astype('int64')

# Clean rate
df.rate = df.rate.replace('[/5]', '', regex=True)
df.rate = df.rate.replace('NEW', 0)
df.rate = df.rate.replace('-', 0).astype('float64')

# Location selection
locations = sorted(df.location.unique())
l = st.selectbox("Select Location", locations)

# Filter data
lo = df[df.location == l]

# --- Top 10 restaurants by avg approx cost ---
gr = lo.groupby('name')['approx_cost'].mean().nlargest(10)

st.subheader("Top 10 Restaurants by Approx Cost")

fig, ax = plt.subplots(figsize=(20, 8))
sb.barplot(x=gr.index, y=gr.values, palette='summer', ax=ax)
plt.xticks(rotation=90)
st.pyplot(fig)

# --- Top 20 restaurants by avg approx cost ---
gr2 = lo.groupby('name')['approx_cost'].mean().nlargest(20)

st.subheader("Top 20 Restaurants by Approx Cost")

fig2, ax2 = plt.subplots(figsize=(20, 8))
sb.barplot(x=gr2.index, y=gr2.values, palette='summer', ax=ax2)
plt.xticks(rotation=90)
st.pyplot(fig2)
