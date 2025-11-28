from fastapi import HTTPException, status 
from sqlalchemy.orm import session
from .. import models, schema, hashing

def create(request: schema.Blog, db: session):
    new_user = models.User(name=request.name,email=request.email,password=hashing.Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def show(id:int, db: session):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f" Blog with id {id} is not available")
    return user 