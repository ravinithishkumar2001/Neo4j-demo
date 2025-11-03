Technology Stack
Backend
Python 3.10+

FastAPI - Modern, fast web framework

Neo4j Python Driver - Official Neo4j database connector

Pydantic - Data validation using Python type annotations

Uvicorn - Lightning-fast ASGI server

Frontend
React 18 - Modern JavaScript library for building user interfaces

Axios - Promise-based HTTP client

CSS3 - Responsive design with gradients and animations

Database
Neo4j Desktop 2.0.5 - Graph database management

Cypher Query Language - Neo4j's powerful graph query language

Project Structure
text
neo4j-movie-demo/
├── backend/
│   ├── api.py              # FastAPI application and endpoints
│   ├── requirements.txt    # Python dependencies
│   └── .env               # Environment variables (create this)
├── movie-frontend/
│   ├── src/
│   │   ├── App.js         # Main React component
│   │   ├── App.css        # Styles
│   │   └── index.js       # React entry point
│   ├── package.json       # Node dependencies
│   └── public/            # Static files
└── README.md              # This file
Database Schema
Nodes
Movie - {title: string, released: number, tagline: string}

Person - {name: string, born: number}

Relationships
(:Person)-[:ACTED_IN {roles: [string]}]->(:Movie)

(:Person)-[:DIRECTED]->(:Movie)

(:Person)-[:PRODUCED]->(:Movie)

Example Graph
text
(Keanu Reeves)-[:ACTED_IN {roles:['Neo']}]->(The Matrix)
(Lana Wachowski)-[:DIRECTED]->(The Matrix)
(Keanu Reeves)-[:ACTED_IN {roles:['Neo']}]->(The Matrix Reloaded)
Prerequisites
Python 3.10 or higher

Node.js 16+ and npm

Neo4j Desktop installed and running

Windows/Mac/Linux operating system

Installation & Setup
1. Neo4j Database Setup
Install Neo4j Desktop from neo4j.com/download

Create a new instance named movie-demo

Start the instance (ensure green "RUNNING" status)

Create a database named movies

Open Neo4j Browser and load sample data (see Data Loading section below)

2. Backend Setup
bash
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install fastapi uvicorn neo4j python-multipart

# Create .env file and update credentials
Update api.py connection settings:

python
URI = "neo4j://127.0.0.1:7687"
USER = "neo4j"
PASSWORD = "your-password-here"  # Update this!
DATABASE = "movies"
3. Frontend Setup
bash
# Create React app
npx create-react-app movie-frontend
cd movie-frontend

# Install dependencies
npm install axios

# Replace src/App.js and src/App.css with provided code
Loading Sample Data
Open Neo4j Browser and execute these queries in separate sections:

Section 1: Create The Matrix

text
CREATE (TheMatrix:Movie {title:'The Matrix', released:1999, tagline:'Welcome to the Real World'}),
(Keanu:Person {name:'Keanu Reeves', born:1964}),
(Carrie:Person {name:'Carrie-Anne Moss', born:1967}),
(Laurence:Person {name:'Laurence Fishburne', born:1961}),
(Hugo:Person {name:'Hugo Weaving', born:1960}),
(LillyW:Person {name:'Lilly Wachowski', born:1967}),
(LanaW:Person {name:'Lana Wachowski', born:1965}),
(JoelS:Person {name:'Joel Silver', born:1952}),
(Keanu)-[:ACTED_IN {roles:['Neo']}]->(TheMatrix),
(Carrie)-[:ACTED_IN {roles:['Trinity']}]->(TheMatrix),
(Laurence)-[:ACTED_IN {roles:['Morpheus']}]->(TheMatrix),
(Hugo)-[:ACTED_IN {roles:['Agent Smith']}]->(TheMatrix),
(LillyW)-[:DIRECTED]->(TheMatrix),
(LanaW)-[:DIRECTED]->(TheMatrix),
(JoelS)-[:PRODUCED]->(TheMatrix)
See the "add more movies" section in previous responses for additional data.

Running the Application
Start Backend (Terminal 1)
bash
cd backend
.\venv\Scripts\activate  # Windows
python api.py
The API will be available at http://localhost:8000
API documentation at http://localhost:8000/docs

Start Frontend (Terminal 2)
bash
cd movie-frontend
npm start
The React app will open at http://localhost:3000

API Endpoints
Base URL: http://localhost:8000
Method	Endpoint	Description
GET	/	Health check
GET	/api/movies?limit=20	Get all movies
GET	/api/movies/{title}	Get movie details with cast
GET	/api/recommendations/{title}?limit=5	Get recommendations
GET	/api/search?q=query	Search movies by title
GET	/api/stats	Get database statistics
Example API Calls
bash
# Get all movies
curl http://localhost:8000/api/movies?limit=10

# Get movie details
curl http://localhost:8000/api/movies/The%20Matrix

# Get recommendations
curl http://localhost:8000/api/recommendations/The%20Matrix

# Search movies
curl http://localhost:8000/api/search?q=matrix

# Get stats
curl http://localhost:8000/api/stats
Example Cypher Queries
Find all movies
text
MATCH (movie:Movie)
RETURN movie.title, movie.released
ORDER BY movie.released DESC
LIMIT 10
Find actors in a movie
text
MATCH (actor:Person)-[r:ACTED_IN]->(movie:Movie {title: 'The Matrix'})
RETURN actor.name, r.roles
Get recommendations
text
MATCH (movie:Movie {title: 'The Matrix'})<-[:ACTED_IN]-(actor)-[:ACTED_IN]->(rec:Movie)
WHERE movie <> rec
RETURN DISTINCT rec.title, COUNT(actor) as shared_actors
ORDER BY shared_actors DESC
LIMIT 5
Find shortest path between two actors
text
MATCH path = shortestPath(
  (actor1:Person {name:"Keanu Reeves"})-[*]-(actor2:Person {name:"Tom Cruise"})
)
RETURN path
Troubleshooting
Connection Refused Error
Ensure Neo4j Desktop instance is RUNNING (green status)

Check connection URI: neo4j://127.0.0.1:7687

Verify password is correct

CORS Issues
Backend has CORS middleware enabled for all origins

Ensure frontend calls the correct API URL

No Recommendations
Add more movies with shared actors

The Matrix sequels share actors with The Matrix

Database Not Found
Create a database named movies in Neo4j Desktop

Ensure you're specifying the correct database name in queries

Demo Features
Browse Movies - View all movies in a responsive grid

Movie Details - Click any movie to see full cast and crew

Smart Search - Type to filter movies in real-time

Recommendations - Based on graph relationships and shared actors

Database Stats - See node counts and graph statistics

Interactive Modals - Smooth transitions and user-friendly interface

Future Enhancements
 Add user authentication

 Implement user ratings and reviews

 Add graph visualization with D3.js

 Create admin panel for CRUD operations

 Add movie genres and keywords

 Implement advanced filtering

 Add pagination for large datasets

 Deploy to cloud (AWS, Azure, or GCP)

Learning Resources
Neo4j Documentation

Cypher Query Language

FastAPI Documentation

React Documentation

Neo4j Graph Academy

Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

License
This project is open source and available under the MIT License.

Author
Nithish Kumar Ravi
Built as a demonstration project for Neo4j graph database capabilities.