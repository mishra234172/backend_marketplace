from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.session import get_db
from src.db.models import MarketplaceTemplate
import json
from datetime import datetime

router = APIRouter(prefix="/templates", tags=["Templates"])

@router.post("/upload")
def upload_template(template: dict, db: Session = Depends(get_db)):
    if "marketplace" not in template or "attributes" not in template:
        raise HTTPException(status_code=400, detail="Both 'marketplace' and 'attributes' are required.")
    market = template["marketplace"]
    attrs = json.dumps(template["attributes"])
    if db.query(MarketplaceTemplate).filter_by(marketplace=market).first():
        raise HTTPException(status_code=400, detail=f"Template for {market} already exists.")
    rec = MarketplaceTemplate(marketplace=market, attributes_json=attrs, created_at=datetime.utcnow())
    db.add(rec)
    db.commit()
    return {"message": f"Template for {market} uploaded!", "id": rec.id}

@router.get("/")
def list_templates(db: Session = Depends(get_db)):
    recs = db.query(MarketplaceTemplate).all()
    return [{"id": r.id, "marketplace": r.marketplace, "created_at": r.created_at} for r in recs]

@router.get("/{marketplace}")
def get_template(marketplace: str, db: Session = Depends(get_db)):
    rec = db.query(MarketplaceTemplate).filter_by(marketplace=marketplace).first()
    if not rec:
        raise HTTPException(status_code=404, detail="Template not found.")
    return {"marketplace": rec.marketplace, "attributes": json.loads(rec.attributes_json)}
