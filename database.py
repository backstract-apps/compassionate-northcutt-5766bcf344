

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-068c890fafd944fda9d456768521cf3b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzA3MTM2NjEsInAiOnsicm9hIjp7Im5zIjpbIjExZWRlNGExLWNiMDgtNDQ2Yi05Njg1LTI1YzdjNWExNjEyZSJdfSwicnciOnsibnMiOlsiMTFlZGU0YTEtY2IwOC00NDZiLTk2ODUtMjVjN2M1YTE2MTJlIl19fSwicmlkIjoiYjM3ZDBiYTMtYzNlNS00ZmNhLWFkOGQtNjcyZWRkYjQ5MzE3In0.kL2RsaAbxHCG687vG4b-V_SdWqaFtGwKWQhudsF1sy994Ejfj2saU5HGa4HYmjF1TUq9jlUefvpM0mWlW8hICw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

