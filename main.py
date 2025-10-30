from fastapi import FastAPI
from src.db.session import Base, engine
from src.routes import templates, seller, mapping

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Marketplace Mapper")

app.include_router(templates.router)
app.include_router(seller.router)
app.include_router(mapping.router)

@app.get("/")
def root():
    return {"message": "Backend running successfully!"}
