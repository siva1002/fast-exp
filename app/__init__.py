import os
from fastapi import FastAPI
shutting_down = lambda : print("Bye...Bye")
from app.connection_manage import ConnectionManager
manager=ConnectionManager()
app = FastAPI(on_shutdown=[shutting_down])
from fastapi.templating import Jinja2Templates
print(os.path.curdir)
templates = Jinja2Templates(directory="app/templates")
secured_api = FastAPI()
app.mount("/sa",secured_api)
from app import api
