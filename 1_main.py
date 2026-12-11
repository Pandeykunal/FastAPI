# Import FastAPI class from the fastapi library
from fastapi import FastAPI

# Create an instance of the FastAPI application
# 'app' is the main application object used to define API endpoints (routes)
app = FastAPI()


# ROUTING:
# @app.get("/") is a decorator that registers this function
# to handle HTTP GET requests at the root URL ("/").
#
# GET is an HTTP method generally used to retrieve data from a server.
@app.get("/")
def home():

    # Return a Python dictionary.
    # FastAPI automatically converts this dictionary into a JSON response.
    return {"message": "Welcome to FastAPI"}