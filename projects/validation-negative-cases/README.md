# Validation & Negative Cases

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Cover product validation with partitions, boundaries and negative cases

## Level

Junior. Allow 1 to 3 hours.

## Prerequisites

The lessons of M02 up to [Invalid Input and Negative Cases](../../modules/m02/negative-cases/README.md). This project uses [Equivalence Partitions](../../modules/m02/equivalence-partitions/README.md), [Boundary Values](../../modules/m02/boundary-values/README.md) and [Parametrized Tests](../../modules/m02/parametrization/README.md) together. The environment is active and the terminal is in the `stockroom` folder.

## Scenario

Stockroom will soon have a form in which suppliers register their own products. Until now, only two people of the team did it, and they knew the rules by heart. Suppliers do not. They will leave fields empty, copy a SKU with a space at the end and write "ten" as the quantity.

`Product` is the only door: whatever it accepts goes to the stock. The person who writes the form also depends on its errors, because the form shows the message of a `ValueError` next to the field. A `TypeError` has another meaning: the form itself sent a value of the wrong type, and the developer must correct it.

These are the rules of the four fields:

| Field | Accepted | Refused with |
|---|---|---|
| `sku` | Three letters from A to Z in uppercase, a hyphen and three digits from 0 to 9, with nothing before or after | `ValueError`: `sku must look like ABC-123` |
| `name` | Any text that has something besides spaces | `ValueError`: `name must not be empty` |
| `quantity` | Whole numbers from 0 up | `ValueError`: `quantity must be at least 0` |
| `reorder_point` | Whole numbers from 0 up | `ValueError`: `reorder_point must be at least 0` |

A value of the wrong type is refused with `TypeError`. The message is the name of the field and `must be text` or `must be a whole number`. `True` and `False` are not numbers for Stockroom, although Python treats them as 1 and 0.

## Requirements

1. Before the code, divide the possible values of each field into groups: the accepted ones and each kind of refused ones. Write down one example of each group.
2. Each refused case has a single invalid field. The other three are valid.
3. Each refused case checks the type of the error and the part of the message that names the field and the rule.
4. Each limit in the table has a case on each side. This includes the number of letters and digits of the SKU.
5. Each field has at least one accepted case next to its limit, such as the smallest valid number.
6. Cases with the same kind of check are parametrized, and each has an ID in words.
7. The suite passes on the original code and catches the nine planted defects.
8. You change only the files in `practice/m09/validation-negative-cases/start`.

## Getting started

The folder has a file that looks complete. It covers four refused products and a valid one:

```python
# practice/m09/validation-negative-cases/start/test_product_form.py
import pytest

from stockroom.rules import Product


@pytest.mark.parametrize(("sku", "name", "quantity", "reorder_point"), [
    ("CAB001", "USB cable", 10, 4),
    ("", "", 10, 4),
    ("cab-001", "USB cable", -5, -4),
    ("CAB-001", None, "10", 4),
])
def test_bad_products_are_refused(sku, name, quantity, reorder_point):
    with pytest.raises(Exception):
        Product(sku, name, quantity, reorder_point)


def test_good_product():
    assert Product("CAB-001", "USB cable", 10, 4)
```

1. Run the checker, as shown in the next section. The file misses almost every defect.
2. For each row of the table, write down how many invalid values it has and which check of `Product` is the first to stop it. The checks are in `stockroom/rules.py`, in the method `__post_init__`, which Python calls when it creates a product.
3. The last row has two problems, a missing name and a quantity in text. Plant the defect that removes the check of the name. The suite still passes. Which error stops this product now?

```bash
python practice/check.py m09/validation-negative-cases --show m09-name-of-any-type
```

4. Write a small function that creates a valid product and receives only the field that changes. With it, each case shows one value.
5. Rewrite the file one field at a time. Start with the SKU, which has the most groups.

## Check your work

```bash
python practice/check.py m09/validation-negative-cases
```

For each `MISSED`, read the description and look for the group of values that it changes. Then ask why your cases did not notice: is the group missing, is there a second problem in the same case, or does the test accept any error?

The checker cannot see whether:

- a group of refused values that has no planted defect is missing, such as a SKU with two letters;
- the IDs say why the value is refused;
- there are ten cases for one group and none for another.

Read the names of your cases without looking at the values, and check them against the table of rules. Then compare with the [solution](solution/README.md).

## Rubric

| Criterion | Needs work | Good | Excellent |
|---|---|---|---|
| Groups | Invalid values chosen at random | Every rule in the table has a refused group | The groups are written down, and each case names the one it represents |
| One problem at a time | Some case has two invalid fields | All the other fields are valid | The shape of the test makes a second problem impossible, because it receives only one field |
| Errors | `Exception`, or a type without a message | Type and message in every case | A failure shows at once which field and which rule |
| Accepted neighbors | Only one ordinary product | The smallest valid number and the format of the SKU are there | Each refused group has an accepted neighbor that differs only in what the rule says |
| Economy | The same case written several times | Parametrized cases with IDs | Each table has one kind of check, and no `if` in the test |

## Extensions

1. The form sends a product with a lowercase SKU and a quantity of -1. Which error should the test expect? Write a test that does not promise more than the rules do.
2. The rule says digits from 0 to 9. Other writing systems have their own digits, and Python knows them. Write a case for a SKU with digits of another system. Which small change in the code would only this case notice?
3. After the lesson [Temporary Files with tmp_path](../../modules/m03/tmp-path/README.md): `load`, in `stockroom/storage.py`, reads products from a file that a person may have edited. Test that a saved product with a negative quantity is refused too. How many of your cases should you repeat there?

## Navigation

[Guide](../../README.md) · [Solution](solution/README.md)
