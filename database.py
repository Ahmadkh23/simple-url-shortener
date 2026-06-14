from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base

DATABASE_URL = "sqlite:///./urls.db"

# connect to db
engine = create_engine(
    DATABASE_URL ,
    connect_args={"check_same_thread": False}
)

# session 
SessionLocal = sessionmaker(bind=engine , autoflush=False , autocommit=False)

Base = declarative_base()
