

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-dbb0c3a10b6f4cabb701d95f6e9a878b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQyNTY0MjcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQxOWVjLTc4MDEtN2EzMC05NjVhLTg4YmI5NzU1NjYyNSJdfSwicnciOnsibnMiOlsiMDE5ZDE5ZWMtNzgwMS03YTMwLTk2NWEtODhiYjk3NTU2NjI1Il19fSwicmlkIjoiZjI2MmE5OWEtNDAyNy00MWUzLWI2OGEtMGNiYWQ3MWI2ZWRkIn0.TVBx_aehFFGehbFAVg5MPM7eqoQ_BAmhp355Kh8WZJO30TdzPueDOMg74uqs7lidQjTRv4fIREjaNagNUp7NAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

