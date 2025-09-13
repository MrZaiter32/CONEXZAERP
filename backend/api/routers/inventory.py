from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import models, schemas
from ..db import get_db


router = APIRouter(prefix="/inventory", tags=["inventory"])


@router.get("/items", response_model=List[schemas.InventoryItemOut])
def list_inventory(db: Session = Depends(get_db)):
    return db.query(models.InventoryItem).order_by(models.InventoryItem.id).all()


@router.post("/movements", response_model=schemas.InventoryMovementOut, status_code=201)
def create_movement(payload: schemas.InventoryMovementCreate, db: Session = Depends(get_db)):
    if payload.type not in ("IN", "OUT"):
        raise HTTPException(status_code=400, detail="type must be IN or OUT")

    product = db.get(models.Product, payload.product_id)
    warehouse = db.get(models.Warehouse, payload.warehouse_id)
    if not product or not warehouse:
        raise HTTPException(status_code=400, detail="Invalid product or warehouse")

    # find or create inventory item
    item = (
        db.query(models.InventoryItem)
        .filter(
            models.InventoryItem.product_id == payload.product_id,
            models.InventoryItem.warehouse_id == payload.warehouse_id,
        )
        .first()
    )
    if not item:
        item = models.InventoryItem(
            product_id=payload.product_id, warehouse_id=payload.warehouse_id, quantity=0
        )
        db.add(item)

    qty = payload.quantity if payload.type == "IN" else -payload.quantity
    new_qty = (item.quantity or 0) + qty
    if new_qty < 0:
        raise HTTPException(status_code=400, detail="Insufficient stock")
    item.quantity = new_qty

    movement = models.InventoryMovement(**payload.dict())
    db.add(movement)
    db.commit()
    db.refresh(movement)
    return movement

