from fastapi import FastAPI, status, HTTPException, Depends
from pydantic import BaseModel
from database import Base
from sqlalchemy import text
from sqlalchemy.orm import Session
import database as db
from models import ProductModel
import service as sv


# quét qua các model của python và tạo ra trên database
Base.metadata.create_all(bind=db.engine)


class ProductCreate(BaseModel):
    sku: str
    name: str
    price: float


app = FastAPI()


@app.get('/connections')
async def test_connection(db: Session = Depends(db.get_db)):

    try:
        db.execute(text('SELECT 1'))

        return {
            "status": "Kết nối thành công"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"kết nối thất bại. Lỗi: {e}"
        )


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(db.get_db)):

    result = sv.create_new_sku(db=db, sku=product.sku,
                               name=product.name, price=product.price)

    return {
        "message": "Thêm sản phẩm thành công",
        "data": result
    }
