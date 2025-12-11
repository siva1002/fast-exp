from app import app,templates
from typing import Union, Annotated, Literal
from fastapi import Body, Query, Request
from app.models import User, PaginateAndShort

@app.get("/")
async def read_root(request:Request):
    return templates.TemplateResponse(request=request,name="index.html")


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: Annotated[PaginateAndShort,Query()]):
    items={}
    print("test")
    if item_id:
        items.update({item_id:q})
    return items

@app.post("/createuser")
async def createuser(user:Annotated[list[User],Body(embed=True)]):
    print(type(user))
    return user
    ...
    #    print(user.gender)
    # return user