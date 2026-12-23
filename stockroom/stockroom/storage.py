"""Save a stock to a JSON file and load it again."""
import json
from dataclasses import asdict

from stockroom.rules import Product
from stockroom.stock import Stock


def save(stock, path):
    """Write the stock to path, replacing the file if it exists."""
    text = json.dumps([asdict(product) for product in stock.products()],
                      ensure_ascii=False, indent=2)
    path.write_text(text + "\n", encoding="utf-8")


def load(path):
    """Return the stock saved in path."""
    try:
        items = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(items, list):
            raise ValueError("the file must contain a list of products")
        return Stock(Product(**item) for item in items)
    except (ValueError, TypeError) as error:
        raise ValueError(f"{path.name} is not a valid stock file") from error
