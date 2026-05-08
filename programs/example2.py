from typing import Annotated
from fastapi import FastAPI, Query

app = FastAPI()

@app.get("/user")
def get_user(name: Annotated[str, Query(min_length=3)]):
    return {"name": name}