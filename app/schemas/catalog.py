from pydantic import BaseModel


class CatalogProductResponse(BaseModel):
    id: int
    name: str
    category: str
    cut: str
    price_per_kg: float
    description: str
    image_id: str
    tag: str | None = None
    available_stock_kg: float
    available: bool
    weight_options: list[str]


class CatalogResponse(BaseModel):
    products: list[CatalogProductResponse]
