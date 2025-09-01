import streamlit as st
from database import get_connection, create_database
import crud
import auth

# Initialize database
create_database()

# Session state for authentication
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'username' not in st.session_state:
    st.session_state.username = None

st.title("🎬 Movie Shelf")

# Authentication section
if not st.session_state.authenticated:
    st.header("🔐 Login")
    
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login"):
            if auth.login_user(username, password):
                st.session_state.authenticated = True
                st.session_state.username = username
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid username or password")
    
    with tab2:
        reg_username = st.text_input("Username", key="reg_username")
        reg_password = st.text_input("Password", type="password", key="reg_password")
        confirm_password = st.text_input("Confirm Password", type="password")
        
        if st.button("Register"):
            if reg_password != confirm_password:
                st.error("Passwords do not match!")
            elif len(reg_password) < 6:
                st.error("Password must be at least 6 characters long!")
            elif auth.user_exists(reg_username):
                st.error("Username already exists!")
            else:
                if auth.register_user(reg_username, reg_password):
                    st.success("Registration successful! Please login.")
                else:
                    st.error("Registration failed!")

else:
    # User is authenticated
    st.sidebar.success(f"Welcome, {st.session_state.username}!")
    
    if st.sidebar.button("Logout"):
        st.session_state.authenticated = False
        st.session_state.username = None
        st.rerun()
    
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
