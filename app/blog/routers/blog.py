from fastapi import APIRouter, Depends,  status, Response, HTTPException
from .. import schema, database, models, oauth2
from typing import List
from sqlalchemy.orm import Session
from ..repository import blog


router = APIRouter(
    #  prefix='/blog',
     tags=['blogs']
)

# Create the blog and store in database
@router.post('/blog', status_code=status.HTTP_201_CREATED, tags=['blogs'])
def create(request: schema.Blog, db:Session = Depends(database.get_db)):
    return blog.create(request,db)
   

@router.get('/blog', response_model=List[schema.ShowBlog],)
def all(db: Session = Depends(database.get_db), current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog.get_all(db)
    


# Update the Blog
@router.put('/blog/{id}', status_code=status.HTTP_202_ACCEPTED)
def update(id:int, request: schema.Blog, db: Session = Depends(database.get_db), current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog.update(id, request, db)


# Delete the blog
@router.delete('/blog/{id}', status_code=status.HTTP_204_NO_CONTENT)
def destroy(id:int, db: Session = Depends(database.get_db),current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog.delete(id, db)


# Fetch Blog using ID
@router.get('/blog/{id}', status_code=200, response_model=schema.ShowBlog)
def show(id:int, response: Response, db: Session = Depends(database.get_db), current_user: schema.User = Depends(oauth2.get_current_user)):
    return blog.show(id, db)
        
        
# Fetch All Blogs from DataBase
# @app.get('/blog', response_model=List[schema.ShowBlog], tags=['blogs'])
# def all(db: Session = Depends(get_db)):
#     blogs = db.query(models.Blog).all()
#     return blogs