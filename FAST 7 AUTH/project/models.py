from sqlmodel import Field, SQLModel


# --- USER MODELS ---
class UserBase(SQLModel):
    username: str = Field(unique=True, index=True, min_length=3, max_length=30)
    is_admin: bool = Field(default=False)


class User(UserBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    hashed_password: str


class UserCreate(SQLModel):
    username: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=6)
    is_admin: bool = False


class UserPublic(UserBase):
    id: int


# --- ITEM MODELS ---
class ItemBase(SQLModel):
    name: str = Field(min_length=2, max_length=50)
    price: float = Field(gt=0, description="Price must be greater than zero")
    is_offer: bool | None = None


class Item(ItemBase, table=True):
    id: int | None = Field(default=None, primary_key=True)


class ItemCreate(ItemBase):
    pass


class ItemUpdate(SQLModel):
    name: str | None = Field(default=None, min_length=2, max_length=50)
    price: float | None = Field(default=None, gt=0)
    is_offer: bool | None = None


# --- ORDER MODELS ---
class OrderBase(SQLModel):
    quantity: int = Field(gt=0, description="Quantity must be at least 1")
    item_id: int = Field(foreign_key="item.id")


class Order(OrderBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")


class OrderCreate(OrderBase):
    pass
