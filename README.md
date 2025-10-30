# Marketplace Product Mapper Backend

Backend-only FastAPI service for uploading marketplace templates, seller CSV/Excel catalogs, mapping their columns, validating data, and storing results.

---

## 🧱 System Design

**Entities**
- MarketplaceTemplate — marketplace schema (e.g., Myntra)
- SellerFile — uploaded CSV/Excel metadata
- Mapping — seller-to-marketplace column mapping

**Database:** SQLite (`marketplace.db`)

---

## 🧩 API Endpoints
| Method | Endpoint | Description |
|---------|-----------|-------------|
| POST | /templates/upload | Upload marketplace template |
| GET | /templates | List templates |
| GET | /templates/{marketplace} | Get template details |
| POST | /seller/upload | Upload seller CSV/Excel |
| GET | /seller/files | List uploaded files |
| POST | /mapping/create | Create mapping & validate |
| GET | /mapping | List mappings |
| GET | /mapping/{id} | Fetch mapping details |

---

## 🧰 Local Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn src.app:app --reload
