from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
import uvicorn



app = FastAPI()

@app.get('/blog')

# Only get 10 published blogs
def index(limit=10,published: bool=True, sort: Optional[str]=None):
    # return published
    if published:
        return {'data' : f'{limit} published blogs from the db'}
    else:
        return {'data' : f'{limit} blogs from the db'}


@app.get('/blog/unpublished')

# get all the unpublished blogs
def unpublished():
    return {'data': 'all unpublished blogs'}


@app.get('/blog/{id}')

# Fetch blog with id = id 
# make sure that before we use the id it is accepted by the function.
def show(id: int):
    return {'data': id}





@app.get('/blog/{id}/comments')

def comments(id):
    # fetch comments of blog with id = id
    return {'data': {'1', '2'}}



class Blog(BaseModel):
    title: str
    body : str
    published : Optional[bool]

@app.post('/blog')
def create_blog(blog:Blog):

    return {'data': f'Blog is created with title as {blog.title}'}



if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=9000)