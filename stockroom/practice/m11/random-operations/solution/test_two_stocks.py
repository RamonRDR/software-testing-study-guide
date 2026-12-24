# practice/m11/random-operations/solution/test_two_stocks.py
import random
import sqlite3
from contextlib import closing

import pytest

from stockroom.database import SqliteStock
from stockroom.rules import InsufficientStock, Product
from stockroom.stock import Stock

SKUS = ["CAB-001", "HUB-001", "KEY-001", "MOU-001"]


def make_products():
    return [Product(sku, f"Product {sku}", quantity=5, reorder_point=2) for sku in SKUS]


@pytest.fixture
def stocks():
    """Return the same products in memory and in a database."""
    with closing(sqlite3.connect(":memory:")) as connection:
        memory, database = Stock(), SqliteStock(connection)
        for product in make_products():
            memory.add(product)
            database.add(product)
        yield memory, database


def random_operation(rng):
    """Choose the name of an operation and its arguments."""
    if rng.random() < 0.5:
        return "receive", (rng.choice(SKUS), rng.randint(1, 20))
    skus = rng.sample(SKUS, rng.randint(1, 4))
    return "remove_all", ({sku: rng.randint(1, 8) for sku in skus},)


def result(stock, operation, arguments):
    """Return what the operation did: nothing special, or the text of the refusal."""
    try:
        getattr(stock, operation)(*arguments)
    except InsufficientStock as error:
        return str(error)
    return "done"


@pytest.mark.parametrize("seed", range(5))
def test_the_database_does_the_same_as_the_memory(stocks, seed):
    memory, database = stocks
    rng = random.Random(seed)
    for step in range(60):
        operation, arguments = random_operation(rng)
        expected = result(memory, operation, arguments)
        where = f"seed {seed}, step {step}: {operation} {arguments}"
        assert result(database, operation, arguments) == expected, where
        assert database.products() == memory.products(), where
