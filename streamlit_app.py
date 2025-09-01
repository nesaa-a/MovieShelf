import streamlit as st
from database import get_connection, create_database
import crud

create_database()

st.title("🎬 Movie Shelf")

menu = ["List Movies", "Add Movie", "Update Movie", "Delete Movie"]
choice = st.sidebar.selectbox("Menu", menu)

with get_connection() as conn:
    if choice == "List Movies":
        movies = crud.get_all_movies(conn)
        st.write(movies)

    elif choice == "Add Movie":
        title = st.text_input("Title")
        desc = st.text_area("Description")
        year = st.number_input("Year", min_value=1900, max_value=2100)
        if st.button("Add"):
            movie = {"title": title, "description": desc, "year": year}
            crud.create_movie(conn, type("obj", (object,), movie))
            st.success("Movie added!")

    elif choice == "Update Movie":
        movie_id = st.number_input("Movie ID", min_value=1)
        title = st.text_input("New Title")
        desc = st.text_area("New Description")
        year = st.number_input("New Year", min_value=1900, max_value=2100)
        if st.button("Update"):
            movie = {"title": title, "description": desc, "year": year}
            result = crud.update_movie(conn, movie_id, type("obj", (object,), movie))
            if result == 0:
                st.error("Movie not found")
            else:
                st.success("Movie updated!")

    elif choice == "Delete Movie":
        movie_id = st.number_input("Movie ID to Delete", min_value=1)
        if st.button("Delete"):
            result = crud.delete_movie(conn, movie_id)
            if result == 0:
                st.error("Movie not found")
            else:
                st.success("Movie deleted!")
