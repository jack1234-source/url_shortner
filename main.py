from pathlib import Path
from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import get_db, redis_client
import models
import schemas
import random 

app = FastAPI()
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")



#Create tables
models.Base.metadata.create_all(bind=models.engine)

def generate_short_url() -> str:
    # Generate a random short URL
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    short_url = ''.join(random.choice(characters) for _ in range(6))
    return short_url

@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse(request,"index.html")

#create a new url mapping
@app.post("/urls/", response_model=schemas.URL)
def create_url(url: schemas.URLBase, db: Session = Depends(get_db)):
    db_query=db.query(models.URL).filter(models.URL.original_url == url.original_url).first()
    if db_query and db_query.original_url == url.original_url:
        raise HTTPException(status_code=400, detail=f"{db_query.short_url}")
    short_url : str = ""
    while True:
        short_url = generate_short_url()
        db_query=db.query(models.URL).filter(models.URL.short_url == short_url).first()
        if not db_query:
            break
    db_url = models.URL(original_url=url.original_url, short_url=short_url)
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    return db_url



@app.get("/{short_url}", response_model=schemas.URL)
def read_url(short_url: str, db: Session = Depends(get_db)):
    value = redis_client.get('foo')
    if value:
        return RedirectResponse(value)
    db_url = db.query(models.URL).filter(models.URL.short_url == short_url).first()
    if db_url is None:
        raise HTTPException(status_code=404, detail="URL not found")
    redis_client.set(db_url.short_url, db_url.original_url, ex=60)
    return RedirectResponse(db_url.original_url)



