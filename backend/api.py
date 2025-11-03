from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from neo4j import GraphDatabase
from typing import List, Optional
from pydantic import BaseModel
from contextlib import asynccontextmanager

# Neo4j connection settings
URI = "neo4j://127.0.0.1:7687"
USER = "neo4j"
PASSWORD = "password123"  
DATABASE = "movies"

driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    yield
    # Shutdown
    driver.close()

app = FastAPI(title="Neo4j Movie API", lifespan=lifespan)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class Movie(BaseModel):
    title: str
    released: int
    tagline: Optional[str] = None

class Actor(BaseModel):
    name: str
    roles: List[str]

class Director(BaseModel):
    name: str
    born: Optional[int] = None

class MovieDetail(BaseModel):
    title: str
    released: int
    tagline: Optional[str]
    actors: List[Actor]
    directors: List[Director]

class Recommendation(BaseModel):
    title: str
    shared_actors: int

# API Endpoints
@app.get("/")
def read_root():
    return {"message": "Neo4j Movie API", "status": "running"}

@app.get("/api/movies", response_model=List[Movie])
def get_movies(limit: int = 10):
    """Get all movies"""
    query = """
    MATCH (movie:Movie)
    RETURN movie.title as title, 
           movie.released as released, 
           movie.tagline as tagline
    ORDER BY movie.released DESC
    LIMIT $limit
    """
    with driver.session(database=DATABASE) as session:
        result = session.run(query, limit=limit)
        movies = [Movie(**record.data()) for record in result]
        return movies

@app.get("/api/movies/{title}", response_model=MovieDetail)
def get_movie_detail(title: str):
    """Get detailed information about a specific movie"""
    
    # Get movie basic info
    movie_query = """
    MATCH (movie:Movie {title: $title})
    RETURN movie.title as title, 
           movie.released as released, 
           movie.tagline as tagline
    """
    
    # Get actors
    actors_query = """
    MATCH (actor:Person)-[r:ACTED_IN]->(movie:Movie {title: $title})
    RETURN actor.name as name, r.roles as roles
    ORDER BY actor.name
    """
    
    # Get directors
    directors_query = """
    MATCH (director:Person)-[:DIRECTED]->(movie:Movie {title: $title})
    RETURN director.name as name, director.born as born
    """
    
    with driver.session(database=DATABASE) as session:
        # Get movie
        movie_result = session.run(movie_query, title=title)
        movie_record = movie_result.single()
        
        if not movie_record:
            raise HTTPException(status_code=404, detail="Movie not found")
        
        # Get actors
        actors_result = session.run(actors_query, title=title)
        actors = [Actor(**record.data()) for record in actors_result]
        
        # Get directors
        directors_result = session.run(directors_query, title=title)
        directors = [Director(**record.data()) for record in directors_result]
        
        return MovieDetail(
            title=movie_record["title"],
            released=movie_record["released"],
            tagline=movie_record["tagline"],
            actors=actors,
            directors=directors
        )

@app.get("/api/recommendations/{title}", response_model=List[Recommendation])
def get_recommendations(title: str, limit: int = 5):
    """Get movie recommendations based on shared actors"""
    query = """
    MATCH (movie:Movie {title: $title})<-[:ACTED_IN]-(actor)-[:ACTED_IN]->(rec:Movie)
    WHERE movie <> rec
    RETURN DISTINCT rec.title as title, COUNT(actor) as shared_actors
    ORDER BY shared_actors DESC
    LIMIT $limit
    """
    
    with driver.session(database=DATABASE) as session:
        result = session.run(query, title=title, limit=limit)
        recommendations = [Recommendation(**record.data()) for record in result]
        return recommendations

@app.get("/api/search")
def search_movies(q: str):
    """Search for movies by title"""
    query = """
    MATCH (movie:Movie)
    WHERE toLower(movie.title) CONTAINS toLower($query)
    RETURN movie.title as title, 
           movie.released as released, 
           movie.tagline as tagline
    LIMIT 10
    """
    
    with driver.session(database=DATABASE) as session:
        result = session.run(query, query=q)
        movies = [dict(record) for record in result]
        return {"results": movies}

@app.get("/api/stats")
def get_stats():
    """Get database statistics"""
    query = """
    MATCH (n)
    RETURN labels(n)[0] as label, COUNT(n) as count
    ORDER BY count DESC
    """
    
    with driver.session(database=DATABASE) as session:
        result = session.run(query)
        stats = [dict(record) for record in result]
        return {"statistics": stats}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
