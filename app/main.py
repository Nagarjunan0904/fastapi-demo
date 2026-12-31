from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import post, user, auth, vote



# models.Base.metadata.create_all(bind=engine) #SQLAlchemy establishing the connection
# Initializing the Instance
app = FastAPI()

origins = ["https://www.google.com"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post.router) # to route to separate modules
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

#Path Operation
@app.get("/")
def root():
    return {"message": "Hello World!!!"}
