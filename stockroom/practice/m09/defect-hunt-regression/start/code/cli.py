# practice/m09/defect-hunt-regression/start/code/cli.py
"""The command line: python -m stockroom --db stock.db list"""
import argparse
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

from stockroom.database import SqliteStock
from stockroom.importer import read_products
from stockroom.rules import InsufficientStock, needs_restock
from stockroom.stock import UnknownProduct


def main(arguments=None):
    """Run one command. Return 0, or 1 when the stock refuses it."""
    options = _parser().parse_args(arguments)
    with closing(sqlite3.connect(options.db)) as connection:
        try:
            return options.run(SqliteStock(connection), options)
        except (InsufficientStock, UnknownProduct, ValueError, OSError) as error:
            print(f"error: {error}", file=sys.stderr)
            return 1


def _parser():
    parser = argparse.ArgumentParser(prog="stockroom", description="A small inventory.")
    parser.add_argument("--db", required=True, help="the SQLite file, created if missing")
    commands = parser.add_subparsers(required=True, metavar="command")
    command = commands.add_parser("list", help="show the products")
    command.set_defaults(run=_list)
    for name, run in (("receive", _receive), ("remove", _remove)):
        command = commands.add_parser(name, help=f"{name} units of one product")
        command.add_argument("sku")
        command.add_argument("amount", type=int)
        command.set_defaults(run=run)
    command = commands.add_parser("import", help="add the products of a CSV file")
    command.add_argument("file", type=Path)
    command.set_defaults(run=_import)
    return parser


def _list(stock, options):
    for product in stock.products():
        mark = "  restock" if needs_restock(product) else ""
        print(f"{product.sku}  {product.quantity:>5}  {product.name}{mark}")
    return 0


def _receive(stock, options):
    stock.receive(options.sku, options.amount)
    print(f"{options.sku} now has {stock.get(options.sku).quantity} units")
    return 0


def _remove(stock, options):
    stock.remove(options.sku, options.amount)
    print(f"{options.sku} now has {stock.get(options.sku).quantity} units")
    return 0


def _import(stock, options):
    """Add the good rows and report the others. Any problem gives exit code 1."""
    result = read_products(options.file)
    problems, added = list(result.problems), 0
    for product in result.products:
        try:
            stock.add(product)
            added += 1
        except ValueError as error:
            problems.append(str(error))
    print(f"{added} products added")
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if result.problems else 0
