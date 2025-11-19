from fastapi import Depends, FastAPI

app = FastAPI()
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker, Mapped, mapped_column, DeclarativeBase, Session as S

engine = create_engine( "sqlite:///./prod.db")
Session = sessionmaker(engine)

def get_session():
 with Session() as s:
  yield s
  s.commit()


class Base(DeclarativeBase):
 ...

class User(Base):
 __tablename__ = "user"
 id:Mapped[int] = mapped_column(primary_key=True)
 username:Mapped[str]
 password:Mapped[str]




@app.get("/")
async def get_data():
 Base.metadata.create_all(engine)



@app.get("/users")
async def get_users(session:S = Depends(get_session)):
 print(session)
 users = session.scalars(select(User))
 return users.all()
@app.post("/")
async def c_data(username:str,session:S = Depends(get_session)):
 user  = User(username = username, password = "1234")
 session.add(user)


 return {"data":f"hello"}
