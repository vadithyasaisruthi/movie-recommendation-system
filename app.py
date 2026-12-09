import streamlit as st
from main import Recommender
st.title('Movie Recommendation System')
@st.cache_resource
def load():
    return Recommender()
model = load()
title = st.selectbox('Choose a movie', model.movies.title.tolist())
k = st.slider('Maximum recommendations', 1, 10, 5)
st.dataframe(model.recommend(title, k), hide_index=True)
st.caption('Similarity is based on descriptive text, not user ratings.')
