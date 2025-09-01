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
        st.subheader("Login to your account")
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login", type="primary"):
            if username and password:
                success, message = auth.login_user(username, password)
                if success:
                    st.session_state.authenticated = True
                    st.session_state.username = username
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
            else:
                st.warning("Please enter both username and password")
    
    with tab2:
        st.subheader("Create a new account")
        reg_username = st.text_input("Username", key="reg_username")
        reg_password = st.text_input("Password", type="password", key="reg_password")
        confirm_password = st.text_input("Confirm Password", type="password")
        
        if st.button("Register", type="primary"):
            if reg_password != confirm_password:
                st.error("Passwords do not match!")
            elif len(reg_password) < 6:
                st.error("Password must be at least 6 characters long!")
            elif len(reg_username) < 3:
                st.error("Username must be at least 3 characters long!")
            else:
                success, message = auth.register_user(reg_username, reg_password)
                if success:
                    st.success(message)
                    # Clear the form
                    st.session_state.reg_username = ""
                    st.session_state.reg_password = ""
                    st.rerun()
                else:
                    st.error(message)

else:
    # User is authenticated
    st.sidebar.success(f"Welcome, {st.session_state.username}! 🎉")
    
    if st.sidebar.button("Logout"):
        st.session_state.authenticated = False
        st.session_state.username = None
        st.rerun()
    
    menu = ["List Movies", "Add Movie", "Update Movie", "Delete Movie"]
    choice = st.sidebar.selectbox("Menu", menu)

    with get_connection() as conn:
        if choice == "List Movies":
            st.header("📚 Movie Collection")
            movies = crud.get_all_movies(conn)
            if movies:
                for movie in movies:
                    with st.expander(f"{movie['title']} ({movie['year']})"):
                        st.write(f"**Description:** {movie['description']}")
                        st.write(f"**ID:** {movie['id']}")
            else:
                st.info("No movies in your collection yet. Add some movies to get started!")

        elif choice == "Add Movie":
            st.header("➕ Add New Movie")
            title = st.text_input("Title")
            desc = st.text_area("Description")
            year = st.number_input("Year", min_value=1900, max_value=2100, value=2024)
            if st.button("Add Movie", type="primary"):
                if title and desc:
                    movie = {"title": title, "description": desc, "year": year}
                    crud.create_movie(conn, type("obj", (object,), movie))
                    st.success("Movie added successfully! 🎬")
                    st.rerun()
                else:
                    st.warning("Please fill in all fields")

        elif choice == "Update Movie":
            st.header("✏️ Update Movie")
            movie_id = st.number_input("Movie ID", min_value=1)
            title = st.text_input("New Title")
            desc = st.text_area("New Description")
            year = st.number_input("New Year", min_value=1900, max_value=2100, value=2024)
            if st.button("Update Movie", type="primary"):
                if title and desc:
                    movie = {"title": title, "description": desc, "year": year}
                    result = crud.update_movie(conn, movie_id, type("obj", (object,), movie))
                    if result == 0:
                        st.error("Movie not found")
                    else:
                        st.success("Movie updated successfully! ✨")
                        st.rerun()
                else:
                    st.warning("Please fill in all fields")

        elif choice == "Delete Movie":
            st.header("🗑️ Delete Movie")
            movie_id = st.number_input("Movie ID to Delete", min_value=1)
            if st.button("Delete Movie", type="primary"):
                if st.checkbox("I confirm I want to delete this movie"):
                    result = crud.delete_movie(conn, movie_id)
                    if result == 0:
                        st.error("Movie not found")
                    else:
                        st.success("Movie deleted successfully! 🗑️")
                        st.rerun()
                else:
                    st.warning("Please confirm deletion")
