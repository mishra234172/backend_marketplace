from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.session import get_db
from src.db.models import Mapping, MarketplaceTemplate
import pandas as pd, json
from datetime import datetime
from src.services.validator import validate_against_template

router = APIRouter(prefix="/mapping", tags=["Mapping"])

@router.post("/create")
def create(body: dict, db: Session = Depends(get_db)):
    if not all(k in body for k in ("marketplace", "seller_file", "mappings")):
        raise HTTPException(status_code=400, detail="marketplace, seller_file, mappings required.")
    mp, sf, mp_map = body["marketplace"], body["seller_file"], body["mappings"]
    try:
        df = pd.read_csv(f"src/uploads/{sf}")
    except:
        raise HTTPException(status_code=400, detail="Seller file not found.")
    tmpl = db.query(MarketplaceTemplate).filter_by(marketplace=mp).first()
    if not tmpl:
        raise HTTPException(status_code=404, detail="Template not found.")
    attrs = json.loads(tmpl.attributes_json)
    transformed = [{mp_map[k]: v for k, v in row.items() if k in mp_map} for _, row in df.iterrows()]
    result = validate_against_template(transformed, tmpl.attributes_json)
    if not result["ok"]:
        return {"status": "error", "errors": result["errors"][:10]}
    rec = Mapping(marketplace=mp, seller_file=sf, mapping_json=json.dumps(mp_map), created_at=datetime.utcnow())
    db.add(rec); db.commit()
    return {"message": f"Mapping for {mp} saved.", "mapping_id": rec.id, "preview": transformed[:5]}

@router.get("/")
def list_all(db: Session = Depends(get_db)):
    maps = db.query(Mapping).all()
    return [{"id": m.id, "marketplace": m.marketplace, "seller_file": m.seller_file} for m in maps]

@router.get("/{id}")
def get_one(id: int, db: Session = Depends(get_db)):
    m = db.query(Mapping).filter_by(id=id).first()
    if not m: raise HTTPException(status_code=404, detail="Mapping not found.")
    return {"id": m.id, "marketplace": m.marketplace, "mapping": json.loads(m.mapping_json)}
