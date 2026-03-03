from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
from starlette.responses import RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from .config import SESSION_SECRET_KEY
from fastapi.staticfiles import StaticFiles
# from fastapi.middleware.cors import CORSMiddleware

from app.routers import access

app = FastAPI()

app.add_middleware(
    SessionMiddleware,
    secret_key=SESSION_SECRET_KEY,
    https_only=False, # Set to True in production to ensure cookies are only sent over HTTPS
    max_age=180) 

app.mount('/static', StaticFiles(directory='static'), name='static')

app.include_router(access.router)

""" app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
) """

templates = Jinja2Templates(directory="templates")


@app.get('/')
def index(request: Request):
    user = request.session.get('user')
    # if user:
    #     return RedirectResponse('Home')
    
    return templates.TemplateResponse(
        name='OauthLogin.html',
        context={'request': request}
    )


@app.get('/home')
def welcome(request: Request):
    user = request.session.get('user')
    if not user:
        return RedirectResponse('/')
    return templates.TemplateResponse(
        name='Home.html',
        context={'request': request, 'user': user}
    )