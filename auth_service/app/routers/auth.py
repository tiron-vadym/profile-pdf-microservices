from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..schemas.user import UserCreate, UserLogin
from ..db.session import AsyncSessionLocal
from ..crud.user import create_user, get_user_by_email
from ..core.security import verify_password
from ..core.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/health")
async def health():
    return {"status": "ok"}


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


@router.post("/register", response_model=dict, status_code=201)
async def register(user: UserCreate, db: AsyncSession = Depends(get_db)):
    existing = await get_user_by_email(db, user.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    user_obj = await create_user(db, user)
    access_token = create_access_token({"sub": user_obj.email})  # твоє JWT
    return {"access_token": access_token}


@router.post("/login")
async def login(user: UserLogin, db: AsyncSession = Depends(get_db)):
    db_user = await get_user_by_email(db, user.email)
    if not db_user or not verify_password(
        user.password, db_user.hashed_password
    ):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token(
        {"sub": str(db_user.id), "email": db_user.email}
    )
    return {"access_token": token, "token_type": "bearer"}
