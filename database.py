

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a9b25f1d8298478f96767b3ffd25cebd-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY0OTgwMzUsInAiOnsicm9hIjp7Im5zIjpbIjhlZmQ5MGQyLWQxNDItNDM1OS1hOTMxLTE2Zjc2YzBjMzJjZiJdfSwicnciOnsibnMiOlsiOGVmZDkwZDItZDE0Mi00MzU5LWE5MzEtMTZmNzZjMGMzMmNmIl19fSwicmlkIjoiNDY0Y2FlNjEtNDViMi00ODFmLTg3ZTYtZmZmZWY4ZDZhZGE1In0.o_orIOq1VD3fJBYqMddl0xHPOvIZi5Qkpc6DII_-WFqHm_5VuxAjJ8Tl3R3VjkdxCzybPrONrrlYltkcaP4WCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

