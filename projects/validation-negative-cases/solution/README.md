# Validation & Negative Cases: Solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## The solution

One file, with the accepted values first and then one test for each kind of refusal:

```python
# practice/m09/validation-negative-cases/solution/test_product.py
import pytest

from stockroom.rules import Product


def make_product(**changes):
    values = {"sku": "CAB-001", "name": "USB cable", "quantity": 10, "reorder_point": 4}
    return Product(**{**values, **changes})


def test_a_valid_product_keeps_the_four_values():
    product = make_product()
    assert (product.sku, product.name) == ("CAB-001", "USB cable")
    assert (product.quantity, product.reorder_point) == (10, 4)


@pytest.mark.parametrize(("field", "value"), [
    pytest.param("sku", "AAA-000", id="first letters and digits"),
    pytest.param("sku", "ZZZ-999", id="last letters and digits"),
    pytest.param("name", "X", id="name with one letter"),
    pytest.param("name", "Cabo único 2 m", id="name with accents and digits"),
    pytest.param("quantity", 0, id="no units"),
    pytest.param("reorder_point", 0, id="reorder point zero"),
])
def test_an_extreme_valid_value_is_accepted(field, value):
    assert getattr(make_product(**{field: value}), field) == value


@pytest.mark.parametrize("sku", [
    pytest.param("", id="empty"),
    pytest.param("cab-001", id="lowercase"),
    pytest.param("CAB001", id="no hyphen"),
    pytest.param("CA-001", id="two letters"),
    pytest.param("CABX-001", id="four letters"),
    pytest.param("CAB-01", id="two digits"),
    pytest.param("CAB-0011", id="four digits"),
    pytest.param("CAB-001 ", id="space at the end"),
    pytest.param(" CAB-001", id="space at the start"),
])
def test_a_sku_with_another_format_is_refused(sku):
    with pytest.raises(ValueError, match="sku must look like ABC-123"):
        make_product(sku=sku)


@pytest.mark.parametrize("name", [
    pytest.param("", id="empty"),
    pytest.param("   ", id="only spaces"),
])
def test_a_name_without_letters_is_refused(name):
    with pytest.raises(ValueError, match="name must not be empty"):
        make_product(name=name)


@pytest.mark.parametrize("field", ["sku", "name"])
@pytest.mark.parametrize("value", [
    pytest.param(None, id="missing"),
    pytest.param(123, id="number"),
])
def test_a_text_field_with_another_type_is_refused(field, value):
    with pytest.raises(TypeError, match=f"{field} must be text"):
        make_product(**{field: value})


@pytest.mark.parametrize("field", ["quantity", "reorder_point"])
def test_a_negative_number_is_refused(field):
    with pytest.raises(ValueError, match=f"{field} must be at least 0"):
        make_product(**{field: -1})


@pytest.mark.parametrize("field", ["quantity", "reorder_point"])
@pytest.mark.parametrize("value", [
    pytest.param(None, id="missing"),
    pytest.param("10", id="text"),
    pytest.param(2.5, id="fraction"),
    pytest.param(True, id="yes or no"),
])
def test_a_number_with_another_type_is_refused(field, value):
    with pytest.raises(TypeError, match=f"{field} must be a whole number"):
        make_product(**{field: value})
```

## Expected result

```text
$ python practice/check.py m09/validation-negative-cases --solution
Tests that pass on the correct code: 32
caught  m09-sku-ignores-what-follows: a SKU with extra characters at the end is accepted
caught  m09-sku-without-hyphen: a SKU without the hyphen is accepted
caught  m02-sku-accepts-lowercase: a SKU with lowercase letters is accepted
caught  m02-name-accepts-spaces: a name with only spaces is accepted
caught  m09-name-of-any-type: a name that is not text loses its documented error
caught  m09-true-counts-as-one: True is accepted as a number
caught  m09-wrong-type-is-value-error: a number of the wrong type raises ValueError
caught  m09-message-names-wrong-field: a wrong reorder point is reported as quantity
caught  m02-minimum-is-refused: the smallest valid number is refused
Planted defects caught: 9 of 9
This does not prove that the suite is complete.
```

A good suite may have more or fewer cases. Compare the groups, not the number.

## Decisions

**What was wrong at the start.** The file had an example for almost every problem, and it noticed almost nothing, for three reasons:

- `pytest.raises(Exception)` accepts any error. Without the check of the name, `None` reaches `self.name.strip()` and causes an `AttributeError`. The product is still refused, but by accident, with a message that helps nobody.
- Three of the four rows had two or more invalid values. In the third, the SKU is refused first, so nobody ever looks at the quantity.
- The only valid product was far from the limits. Nobody asked whether 0 units is a valid quantity.

**The groups of the SKU.** The format has a fixed number of letters and digits, so each count is a boundary: two and four letters, two and four digits. The hyphen, uppercase and what comes before or after are separate groups. The space at the end deserves its own case, because it is what people copy from a spreadsheet, and because it is invisible in a report.

**More cases than defects.** Nine cases would be enough for the nine defects. The others exist because the rule has more parts than the checker has defects. A SKU with two letters is refused today, and a change in the pattern could accept it tomorrow.

**`make_product` receives only what changes.** In `make_product(quantity=-1)`, the reader sees the one invalid value, and a second problem cannot come in by carelessness.

**The two number fields share their tests.** The rule is the same for both, and the message has the name of the field. That name matters: with the defect `m09-message-names-wrong-field`, the product is refused with the right type, and the form shows the error next to the wrong field.

**Alternatives refused:**

- One big table with the four fields, the error and the message in each row. It would work, but the reader would have to compare rows to see what is different. A test for each kind of refusal has a name that says the rule.
- Checking the message with `==`. `match` looks for the text inside the message, which is enough here: the field and the rule. If the message gains a detail at the end, the test stays valid.
- A case for each letter and digit. They are in the same group. The first and the last of each, `AAA-000` and `ZZZ-999`, are the limits.

## Extensions

**1. Two problems.** The rules say that each value is refused, but not which check comes first. The test should promise only that:

```python
# practice/m09/validation-negative-cases/extension/test_two_problems.py
import pytest

from stockroom.rules import Product


def test_a_product_with_two_problems_is_refused():
    with pytest.raises(ValueError):
        Product("cab-001", "USB cable", quantity=-1, reorder_point=4)
```

Both errors are a `ValueError`, so the test passes in either order. If the form needed to show all the problems at once, that would be a new rule, and `Product` would have to change. This is the only place where a case with two problems makes sense, because the two problems are the subject.

**2. Digits of another writing system.** The case uses three Arabic-Indic digits, written as codes so that any editor shows them well:

```python
# practice/m09/validation-negative-cases/extension/test_other_digits.py
import pytest

from stockroom.rules import Product


def test_digits_of_another_alphabet_are_refused():
    sku = "CAB-\u0661\u0662\u0663"
    assert sku[4:].isdigit()
    with pytest.raises(ValueError, match="sku must look like ABC-123"):
        Product(sku, "USB cable", quantity=10, reorder_point=4)
```

The small change is `\d` in place of `[0-9]` in the pattern. In Python, `\d` accepts the digits of any writing system. The suite of the solution misses that change, and none of the nine defects shows it. Whether it deserves a permanent test depends on who can write a SKU. For a form open to other companies, it does.

**3. The saved file.** `load` creates each `Product` again, so the validation also applies there. The error, however, is another one, because the person has to correct a file:

```python
# practice/m09/validation-negative-cases/extension/test_saved_file.py
import pytest

from stockroom.storage import load

PRODUCT = '[{"sku": "CAB-001", "name": "USB cable", "quantity": %s, "reorder_point": 4}]'


@pytest.fixture
def path(tmp_path):
    return tmp_path / "stock.json"


def test_a_saved_product_with_a_negative_quantity_is_refused(path):
    path.write_text(PRODUCT % "-1", encoding="utf-8")
    with pytest.raises(ValueError, match="stock.json is not a valid stock file"):
        load(path)


def test_the_same_file_with_a_valid_quantity_is_loaded(path):
    path.write_text(PRODUCT % "0", encoding="utf-8")
    assert load(path).get("CAB-001").quantity == 0
```

One refused case and its accepted neighbor are enough. They prove that `load` uses the validation. The rules of each field are already tested where they live, and repeating the whole table here would make two suites change with each rule.

## Navigation

[Guide](../../../README.md) · [Project](../README.md)
