from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from src.db.session import get_db
from src.db.models import SellerFile
import pandas as pd
import json, os
from datetime import datetime

router = APIRouter(prefix="/seller", tags=["Seller Files"])
UPLOAD_DIR = "src/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
def upload(file: UploadFile = File(...), db: Session = Depends(get_db)):
    path = os.path.join(UPLOAD_DIR, file.filename)
    with open(path, "wb") as f:
        f.write(file.file.read())
    try:
        df = pd.read_csv(path) if file.filename.endswith(".csv") else pd.read_excel(path)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    cols = list(df.columns)
    sample = df.head(5).to_dict(orient="records")
    rec = SellerFile(filename=file.filename, columns_json=json.dumps(cols), row_count=len(df))
    db.add(rec)
    db.commit()
    return {"message": "File uploaded", "file_id": rec.id, "columns": cols, "sample_rows": sample, "row_count": len(df)}

@router.get("/files")
def files(db: Session = Depends(get_db)):
    all_files = db.query(SellerFile).all()
    return [{"id": f.id, "filename": f.filename, "row_count": f.row_count, "uploaded_at": f.uploaded_at} for f in all_files]
