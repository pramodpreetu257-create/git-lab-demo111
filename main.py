from fastapi import FastAPI
from fastapi.responses import HTML Response import pathlib
app=FastAPI()
@app.get("/")
async def read_root():
    return{"message":"hello world"}
@app.get("/items/{item_id}")
async def read_item(item_id:int):
    return {"item_id":item_id}
@app.get("/page",response_class=HTMLResponse)
async def get_page():
    