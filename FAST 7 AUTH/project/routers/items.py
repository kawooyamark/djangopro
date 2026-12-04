from fastapi import APIRouter, HTTPException
from sqlmodel import select
from database import SessionDep
from models import Item, ItemCreate, ItemUpdate
from security import AdminUser

router = APIRouter(prefix="/items", tags=["Items"])


@router.post("/", response_model=Item)
def create_item(item: ItemCreate, session: SessionDep, admin: AdminUser):
    db_item = Item.model_validate(item)
    session.add(db_item)
    session.commit()
    session.refresh(db_item)
    return db_item


@router.get("/", response_model=list[Item])
def read_items(session: SessionDep):
    return session.exec(select(Item)).all()


@router.patch("/{item_id}", response_model=Item)
def update_item(
    item_id: int, item: ItemUpdate, session: SessionDep, admin: AdminUser
):
    db_item = session.get(Item, item_id)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")

    item_data = item.model_dump(exclude_unset=True)
    db_item.sqlmodel_update(item_data)

    session.add(db_item)
    session.commit()
    session.refresh(db_item)
    return db_item


@router.delete("/{item_id}")
def delete_item(item_id: int, session: SessionDep, admin: AdminUser):
    item = session.get(Item, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    session.delete(item)
    session.commit()
    return {"ok": True, "message": f"Item {item_id} deleted"}
