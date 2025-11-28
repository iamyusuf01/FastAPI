from fastapi import APIRouter, Depends, status, HTTPException
from .. import schema, models, database, token
from sqlalchemy.orm import session
from ..hashing import Hash
from fastapi.security import  OAuth2PasswordRequestForm





router = APIRouter(
    tags=['Authenctication']
)

@router.post('/login')
def login(request: OAuth2PasswordRequestForm = Depends(), db: session = Depends(database.get_db)):
    user = db.query(models.User).filter(models.User.email == request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Invalid Credentials')
    if not Hash.verify_password(request.password, user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Incorrect Password')
    
    access_token = token.create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

