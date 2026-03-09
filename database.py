

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-9fd847dab73f45d2adde42236504e398-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMwNjExOTUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkMmFlLWI5MDEtN2ZmZC1iMTg1LTA0YzNhZWM2YzU0NiJdfSwicnciOnsibnMiOlsiMDE5Y2QyYWUtYjkwMS03ZmZkLWIxODUtMDRjM2FlYzZjNTQ2Il19fSwicmlkIjoiYWQ1ZjY2NzktYzQ2Ny00ZmJjLTg1YWItMGM5YmM1NTE4YjgxIn0.Swrr9Dnqnz6WFeQZTbJDjySGcOM5fqpiWiZm-BqBctdHNSJaKf-BTymt2VSghof9-hcyR6aGeh810MqktjgfDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

