from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import hash_password
from app.core.exceptions import BadRequestError
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.core.security import hash_password, verify_password, create_access_token
from app.core.exceptions import UnauthorizedError
from app.schemas.user import UserCreate, UserResponse, LoginRequest, TokenResponse
from app.core.security import get_current_user_email


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserResponse)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise BadRequestError("Bu email zaten kayitli")

    new_user = User(
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)    

    return new_user

@router.post("/login", response_model=TokenResponse)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == login_data.email).first()

    if not user or not verify_password(login_data.password, user.hashed_password):
        raise UnauthorizedError("Email veya sifre hatali")

    token = create_access_token(data={"sub": user.email})
    return TokenResponse(access_token=token)


@router.get("/me")
def get_me(current_user_email: str = Depends(get_current_user_email)):
    return {"email": current_user_email}