import streamlit as st
import joblib
import pickle

st.title('Movie Recommendation System')
st.write('Welcome to movie recommendation platform')

with open('movies.pickle','rb')as m:
    movies=pickle.load(m)

similarity=joblib.load('similarity.joblib')


movie_names=movies['title'].values

def recommend(name_movie):
    movie_index=movies[movies['title']==name_movie].index[0]
    recommendation=similarity[movie_index]
    movies_list=sorted(enumerate(recommendation),reverse=True,key=lambda x:x[1])[1:6]
    recommended_movies=[]
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

name_movie=st.selectbox('Enter the movie name:',movie_names)

if st.button('Recommend'):
    r=recommend(name_movie)
    st.write('The Recommended movies are:')
    for i in r:
        st.write(i)