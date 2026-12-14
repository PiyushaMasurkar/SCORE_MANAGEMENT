
from fastapi import FastAPI

# Create our FastAPI application
app = FastAPI(title="Checkpoint Score Management System")

# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to Checkpoint Score Management System",
        "status": "Backend is running"
    }

# Public scoreboard route
@app.get("/scoreboard")
def scoreboard():
    return {
        "message": "Public Scoreboard",
        "status": "Under Development"
    }

# Public leaderboard route
@app.get("/leaderboard")
def leaderboard():
    return {
        "message": "Team Leaderboard",
        "status": "Under Development"
    }

# Referee login route
@app.get("/referee/login")
def referee_login():
    return {
        "message": "Referee Login",
        "status": "Under Development"
    }