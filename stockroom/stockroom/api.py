"""A small web API over a stock. Only the lesson about APIs needs FastAPI."""
from dataclasses import asdict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from stockroom.rules import InsufficientStock
from stockroom.stock import UnknownProduct


class Removal(BaseModel):
    amount: int = Field(ge=1, strict=True)


def create_app(stock):
    """Return an application that reads and changes this stock."""
    app = FastAPI(title="Stockroom")

    @app.get("/products")
    def list_products():
        return [asdict(product) for product in stock.products()]

    @app.get("/products/{sku}")
    def get_product(sku: str):
        try:
            return asdict(stock.get(sku))
        except UnknownProduct as error:
            raise HTTPException(404, str(error)) from None

    @app.post("/products/{sku}/removals")
    def remove_units(sku: str, removal: Removal):
        try:
            stock.remove(sku, removal.amount)
        except UnknownProduct as error:
            raise HTTPException(404, str(error)) from None
        except InsufficientStock as error:
            raise HTTPException(409, str(error)) from None
        return asdict(stock.get(sku))

    return app
