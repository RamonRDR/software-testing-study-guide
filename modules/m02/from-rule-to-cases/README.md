# From a Rule to Test Cases

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Turn a written rule into a list of cases with inputs and expected results

## Prerequisites

[Reading Reports and Exit Codes](../../../modules/m01/reading-reports/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

A test case is one situation: concrete inputs and one expected result. A written rule usually contains more than one case, and the ones that are easy to miss are not in the name of the function.

To go from the rule to the cases:

1. Copy the rule in words, from the documentation or from the person who decides.
2. Split it into parts. Each part is something that could be broken alone.
3. For each part, write inputs and the expected result, with real values.
4. Ask which defect each case would find. A case with no answer can go.

If you cannot fill in the expected result, the rule is incomplete. Do not run the code to find out: the code may be the one that is wrong. Ask whoever decides the rule.

## Examples

`Stock`, in `stockroom/stock.py`, keeps the products together. `Stock([...])` starts with a list of products, and `get` returns the product with a given SKU. The rule for a new product has two sentences:

```python
# from stockroom/stock.py
    def add(self, product):
        """Add a new product. Each SKU appears only once."""
        if product.sku in self._products:
            raise ValueError(f"{product.sku} is already in the stock")
        self._products[product.sku] = product
```

The name `add` suggests only the first sentence. The list has one case for each:

| Part of the rule | Inputs | Expected result |
|---|---|---|
| Add a new product | An empty stock and the product `CAB-001` | `get("CAB-001")` returns that product |
| Each SKU appears only once | A stock with `CAB-001` and another product `CAB-001` | `ValueError`, "CAB-001 is already in the stock" |

Only then write the tests, one for each row:

```python
# practice/m02/from-rule-to-cases/example/test_add.py
import pytest

from stockroom.rules import Product
from stockroom.stock import Stock


def make_cable(name="USB cable"):
    return Product("CAB-001", name, quantity=10, reorder_point=4)


def test_an_added_product_is_in_the_stock():
    stock = Stock()
    stock.add(make_cable())
    assert stock.get("CAB-001") == make_cable()


def test_a_repeated_sku_is_refused():
    stock = Stock([make_cable()])
    with pytest.raises(ValueError, match="CAB-001 is already in the stock"):
        stock.add(make_cable(name="Another cable"))
```

## Expected results

```text
$ python -m pytest -q practice/m02/from-rule-to-cases/example
..                                                                       [100%]
2 passed in 0.02s
```

If someone deletes the check for repeated SKUs, the first test still passes, because the stock starts empty there. Only the second one fails. A suite made from the name of the function would have missed it.

## Common errors

Starting from the code and writing one test for each function: the parts of the rule stay hidden. Writing "a valid product" as an input: without values, two people will test different things. Putting all the parts in one test: the first one that fails hides the others.

## Safety

A list of cases can come from a real report. Copy the situation, not the data: use invented names, SKUs and quantities.

## Guided activity

`to_restock` tells which products must be bought. The rule is in one sentence:

```python
# from stockroom/stock.py
    def to_restock(self):
        """Return the SKUs that need restock, in order."""
        return [p.sku for p in self.products() if rules.needs_restock(p)]
```

A product needs restock when it is at or below its reorder point. The current test passes and finds none of the planted defects:

```python
# practice/m02/from-rule-to-cases/start/test_to_restock.py
from stockroom.rules import Product
from stockroom.stock import Stock


def test_to_restock():
    stock = Stock([Product("MOU-001", "Mouse", quantity=3, reorder_point=5)])
    assert stock.to_restock() == ["MOU-001"]
```

First, split the sentence and write a table like the one above. Then replace the test in `practice/m02/from-rule-to-cases/start/test_to_restock.py` with one test for each case, and run:

```bash
python -m pytest -q practice/m02/from-rule-to-cases/start
python practice/check.py m02/from-rule-to-cases
```

Which part of the sentence can a stock with a single product never check? Compare with the [answer](../answers/README.md#from-a-rule-to-test-cases).

## Summary

Split the rule into parts, give each part concrete inputs and an expected result, and only then write code. An empty cell in the table is a question about the rule.

## Navigation

[Guide](../../../README.md) · [Next: Equivalence Partitions](../equivalence-partitions/README.md)
