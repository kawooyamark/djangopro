from fastapi import APIRouter, HTTPException
from sqlmodel import select
from database import SessionDep
from models import Item, Order, OrderCreate
from security import CurrentUser

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=Order)
def create_order(
    order: OrderCreate, session: SessionDep, current_user: CurrentUser
):
    item = session.get(Item, order.item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item does not exist")

    db_order = Order(
        item_id=order.item_id,
        quantity=order.quantity,
        user_id=current_user.id,
    )
    session.add(db_order)
    session.commit()
    session.refresh(db_order)
    return db_order


@router.get("/", response_model=list[Order])
def read_orders(session: SessionDep, current_user: CurrentUser):
    if current_user.is_admin:
        return session.exec(select(Order)).all()
    return session.exec(
        select(Order).where(Order.user_id == current_user.id)
    ).all()


@router.delete("/{order_id}")
def delete_order(
    order_id: int, session: SessionDep, current_user: CurrentUser
):
    order = session.get(Order, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.user_id != current_user.id and not current_user.is_admin:
        raise HTTPException(
            status_code=403, detail="Not allowed to cancel this order")

    session.delete(order)
    session.commit()
    return {"ok": True}
