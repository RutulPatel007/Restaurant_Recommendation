import streamlit as st
from recommender import RestaurantRecommender
import pandas as pd

# -----------------------------
# App Configuration
# -----------------------------
st.set_page_config(
    page_title="Restaurant Recommendation System",
    page_icon="🍽️",
    layout="centered",
)

# -----------------------------
# Initialize Recommender
# -----------------------------
@st.cache_resource
def load_recommender():
    return RestaurantRecommender("data/zomato.csv")

rec = load_recommender()

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("🍽️ Restaurant Recommendation System")
st.markdown(
    """
    Discover restaurants similar to your favorite ones!
    Select a restaurant you like, and we'll recommend similar ones
    based on **reviews, cuisines, and ratings**.
    """
)

# Dropdown for restaurant selection
restaurant_names = rec.df['name'].unique()
selected_restaurant = st.selectbox("Choose a restaurant you like:", sorted(restaurant_names))

top_n = st.slider("Number of recommendations", min_value=1, max_value=20, value=5)

# Get recommendations
if st.button("Get Recommendations"):
    try:
        recommendations = rec.recommend(selected_restaurant, top_n=top_n)

        st.subheader(f"Top {top_n} Restaurants Similar to '{selected_restaurant}' 🍴")
        st.dataframe(recommendations)

        # Display nicely
        for _, row in recommendations.iterrows():
            st.markdown(f"### **{row['name']}**")
            st.write(f"🍳 *Cuisine:* {row['cuisines']}")
            st.write(f"📍 *Location:* {row['location']}")
            st.write(f"⭐ *Rating:* {row['rate']}")
            st.write(f"💰 *Cost for Two:* {row['cost']}")
            st.markdown("---")

    except ValueError as e:
        st.error(str(e))

# -----------------------------
# Footer
# -----------------------------
st.markdown(
    """
    ---
    **Built with ❤️ using Streamlit**  
    """
)