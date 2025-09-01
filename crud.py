def create_movie(conn, movie):
    cursor = conn.cursor()
    
    # Handle both Pydantic models and dictionary objects
    if hasattr(movie, 'dict'):
        movie_data = movie.dict()
    else:
        movie_data = movie
    
    cursor.execute(
        "INSERT INTO movies (title, description, year) VALUES (?, ?, ?)",
        (movie_data['title'], movie_data['description'], movie_data['year'])
    )
    conn.commit()
    
    if hasattr(movie, 'dict'):
        return {"id": cursor.lastrowid, **movie.dict()}
    else:
        return {"id": cursor.lastrowid, **movie_data}

def get_all_movies(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, year FROM movies")
    rows = cursor.fetchall()
    return [{"id": r[0], "title": r[1], "description": r[2], "year": r[3]} for r in rows]

def update_movie(conn, movie_id, movie):
    cursor = conn.cursor()
    
    # Handle both Pydantic models and dictionary objects
    if hasattr(movie, 'dict'):
        movie_data = movie.dict()
    else:
        movie_data = movie
    
    cursor.execute(
        "UPDATE movies SET title=?, description=?, year=? WHERE id=?",
        (movie_data['title'], movie_data['description'], movie_data['year'], movie_id)
    )
    conn.commit()
    return cursor.rowcount

def delete_movie(conn, movie_id):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM movies WHERE id=?", (movie_id,))
    conn.commit()
    return cursor.rowcount
