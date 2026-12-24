# The Stockroom Project

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Describe the rules of the Stockroom project and find each one in its code

## Prerequisites

[Virtual Environment and Pinned Dependencies](../python-environment/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

You cannot test a rule that you do not know. Before you write tests, read what the code promises.

Stockroom keeps products. Its rules are in one file, `stockroom/rules.py`, with one class and three functions. The other files of the project build on it, and later modules present them:

| Rule | Where | When the rule is broken |
|---|---|---|
| The SKU looks like `ABC-123`, and the name is not empty | `Product` | `TypeError` or `ValueError` |
| Quantity and reorder point are whole numbers, zero or more | `Product` | `TypeError` or `ValueError` |
| Receiving adds units, at least one | `receive` | `TypeError` or `ValueError` |
| Removing takes units, at least one and never more than the stock | `remove` | `InsufficientStock`, or the same errors as `receive` |
| At or below the reorder point, the product needs restock | `needs_restock` | Not applicable: it answers yes or no |

These functions are pure: the result depends only on the arguments, and nothing outside changes. `receive` and `remove` return a new product and leave the original as it was. Code like this is the easiest to test, so the guide starts here.

## Examples

Open the Python prompt in the `stockroom` folder:

```bash
python
```

Type the lines that begin with `>>>`, one by one:

```pycon
>>> from stockroom.rules import Product, needs_restock, receive, remove
>>> cable = Product("CAB-001", "USB cable", quantity=10, reorder_point=4)
>>> receive(cable, 5)
Product(sku='CAB-001', name='USB cable', quantity=15, reorder_point=4)
>>> remove(cable, 7)
Product(sku='CAB-001', name='USB cable', quantity=3, reorder_point=4)
>>> needs_restock(remove(cable, 7))
True
>>> cable.quantity
10
>>> remove(cable, 11)
Traceback (most recent call last):
  ...
stockroom.rules.InsufficientStock: CAB-001 has 10 units, cannot remove 11
```

To leave, type `exit()`.

## Expected results

Each result matches one row of the table. Look at two of them. After the calls, `cable.quantity` is still 10, because the functions return new products. And removing 11 of 10 units raises an error with the SKU and both numbers, instead of leaving a negative stock. In your terminal, the traceback shows more lines where the example has three dots.

## Common errors

"No module named stockroom.rules": the prompt was opened in another folder. Expecting `receive(cable, 5)` to change `cable`: keep the returned value in a variable. Guessing a rule from the name of the function: read the code and its text, and ask when they disagree.

## Safety

The prompt runs what you type. Here everything stays in memory, and the products are fictional.

## Guided activity

Without running anything, answer by reading `stockroom/rules.py`, and note the line that decides each answer:

1. Can you remove all 10 units from a product with 10?
2. Is `cab-001` a valid SKU?
3. A product has 4 units and its reorder point is 4. Does it need restock?
4. What happens if you receive 0 units?
5. What happens if the amount is `True`?

Then check each answer at the prompt and compare with the [answer](../answers/README.md#the-stockroom-project).

## Summary

The rules of Stockroom fit in one class and three functions. Each rule has a line in the code, and each one will need a test that can fail.

## Navigation

[Guide](../../../README.md) · [Previous: Virtual Environment and Pinned Dependencies](../python-environment/README.md) · [Next: Your First Test](../first-test/README.md)
