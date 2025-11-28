from fastapi import APIRouter, Depends,  status, Response, HTTPException
from .. import schema, database, models, hashing
from typing import List
from sqlalchemy.orm import Session
from ..repository import user


router = APIRouter(
    # prefix='/user',
    tags=['users']
)


# pwd_cxt = CryptContext(schemes=['bcrypt'], deprecated='auto')
# Create User
@router.post('/user', response_model=schema.ShowUser)
def create_user(request: schema.User, db: Session = Depends(database.get_db)):  
    return user.create(request, db)
    
    

@router.get('/user/{id}', response_model=schema.ShowUser)
def get_user(id:int, db: Session = Depends(database.get_db)):
    return user.show(id, db)   