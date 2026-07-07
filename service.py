# service
from sqlalchemy.orm import Session
from models import ProductModel


def create_new_sku(db: Session, sku: str, name: str, price: float):

    new_product = ProductModel(
        sku=sku,
        name=name,
        price=price
    )
    
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product
