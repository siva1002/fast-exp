from app import secured_api
from fastapi import Request

@secured_api.get("/")
async def root(request:Request):
    print(  dir(request))
    print(request.scope)
    return {"message":"Secured API"}