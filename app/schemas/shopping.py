from pydantic import BaseModel


class ProductResponse(BaseModel):
    product_name: str
    price_per_kg: float
    available_stock_kg: float
    available: bool


class ShoppingResponse(BaseModel):
    message: str
    products: list[ProductResponse]
    requires_confirmation: bool