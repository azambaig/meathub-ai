import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.schemas.catalog import CatalogProductResponse, CatalogResponse
from app.tools.catalog import PRODUCTS

app = FastAPI(title="MeatHub AI API", version="1.0.0")

origins = [
    origin.strip()
    for origin in os.getenv(
        "MEATHUB_WEB_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000"
    ).split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/products", response_model=CatalogResponse)
def list_products() -> CatalogResponse:
    """Return the current catalogue used by MeatHub AI's shopping tools."""
    products = [
        CatalogProductResponse(
            id=product["id"],
            name=product["name"],
            category=product["category"],
            cut=product["cut"],
            price_per_kg=product["price"],
            description=product["description"],
            image_id=product["image_id"],
            tag=product.get("tag"),
            available_stock_kg=product["stock_kg"],
            available=product["available"],
            weight_options=product["weights"],
        )
        for product in PRODUCTS
    ]
    return CatalogResponse(products=products)
