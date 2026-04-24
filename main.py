from fastapi import FastAPI
from game import play_round
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

@app.get("/") #  This is a decorator that tells the application to listen for HTTP GET requests at the root path (/). 
              #  When a request is made to this path, the home function will be executed.
def home():   # This is the "path operation function." It is the Python function that the framework will execute whenever it receives a request matching the method and path defined above
    return {"message": "Game server running"} # This line returns a JSON response with a message indicating that the game server is running. The response will be sent back to the client that made the request to the root path (/).

@app.get("/play")
def play(player: str):
    return play_round(player)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)