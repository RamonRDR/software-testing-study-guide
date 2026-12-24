# Reproducing a Defect

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Turn a bug report into steps that fail every time

## Prerequisites

[Logs and Captured Output](../logs-and-captured-output/README.md), with the environment active and the terminal in the `stockroom` folder.

## Concepts

Reproducing a defect means making it happen when you want. A report says that something went wrong once. A reproduction has steps that fail every time, for anyone. Until you have one, you cannot be sure that you understood the defect, nor that you corrected it.

A report becomes a test when it answers three questions:

1. **What went in?** The exact values, and not a description of them.
2. **What came out?** The wrong result or the complete message.
3. **What should have come out?** The rule that was broken.

If the defect appears only sometimes, some input is missing from the report. Look for what was different that time: the date, the content of a file, a setting, an earlier action. Then fix that value in the test.

## Examples

A customer wrote on Friday, 15 January 2027: "Yesterday I placed an order and the program promised delivery on a Saturday. You do not deliver on weekends! I tried again today and it said Monday."

The rule is "two days after the order, and a weekend moves it to Monday". The same action gave two results, so an input is hidden. Here it is the day of the order. The function receives the date, so each test can fix one:

```python
# practice/m06/reproducing-a-defect/example/test_delivery.py
from datetime import date, timedelta


def delivery_day(today):
    """Two days after the order. A weekend moves it to Monday."""
    day = today + timedelta(days=2)
    if day.weekday() > 5:
        day += timedelta(days=1)
    return day


def test_order_on_friday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 15)) == date(2027, 1, 18)


def test_order_on_thursday_arrives_on_monday():
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
```

```bash
python -m pytest -q --tb=short practice/m06/reproducing-a-defect/example
```

## Expected results

```text
$ python -m pytest -q --tb=short practice/m06/reproducing-a-defect/example
.F                                                                       [100%]
=================================== FAILURES ===================================
___________________ test_order_on_thursday_arrives_on_monday ___________________
practice/m06/reproducing-a-defect/example/test_delivery.py:18: in test_order_on_thursday_arrives_on_monday
    assert delivery_day(date(2027, 1, 14)) == date(2027, 1, 18)
E   assert datetime.date(2027, 1, 16) == datetime.date(2027, 1, 18)
E    +  where datetime.date(2027, 1, 16) = delivery_day(datetime.date(2027, 1, 14))
E    +    where datetime.date(2027, 1, 14) = date(2027, 1, 14)
E    +  and   datetime.date(2027, 1, 18) = date(2027, 1, 18)
=========================== short test summary info ============================
FAILED practice/m06/reproducing-a-defect/example/test_delivery.py::test_order_on_thursday_arrives_on_monday
1 failed, 1 passed in 0.02s
```

The order of Friday is right, as the customer said. The order of Thursday, 14 January, gives 16 January, a Saturday, and the rule asks for Monday, 18 January. This test fails today, tomorrow and on any computer. Now there is something to investigate.

## Common errors

Trying once with your own values, seeing it work, and answering that there is no defect. Using `date.today()` in the test: it would fail only on some days, like the program. Reproducing another defect: compare the failure with the report, because an error for a different reason proves nothing.

## Safety

A real file from a customer can contain personal data. Do not add it to the repository. Write a small one with invented data that causes the same failure.

## Guided activity

A colleague of the purchasing team reports about the previous version of Stockroom: "The program refuses the product file from our supplier. I opened it, and the columns are right. I copied everything into a new file in my editor, and that one works!" The message was:

```text
ValueError: products.csv must have the columns sku, name, quantity, reorder_point
```

You asked for the beginning of the file, read as bytes, that is, without converting it to text:

```text
b'\xef\xbb\xbfsku,name,quantity,reorder_point\r\n'
```

This first test tries to reproduce the report, but it passes even with the defect:

```python
# practice/m06/reproducing-a-defect/start/test_supplier_file.py
from stockroom.importer import read_products

TEXT = "sku,name,quantity,reorder_point\nCAB-001,USB cable,10,4\n"


def test_the_file_of_the_supplier_is_imported(tmp_path):
    path = tmp_path / "products.csv"
    path.write_text(TEXT, encoding="utf-8")
    assert [product.sku for product in read_products(path).products] == ["CAB-001"]
```

```bash
python practice/check.py m06/reproducing-a-defect
```

Compare the bytes with `TEXT`. What does the file of the supplier have that yours does not? Change the test so that it writes such a file. `path.write_bytes(b"...")` writes exactly the bytes that you give. The current Stockroom is already corrected, so the test must pass there. The checker plants the defect of the previous version. To see your test fail, and compare the message with the report, use:

```bash
python practice/check.py m06/reproducing-a-defect --show m06-supplier-file-refused
```

Compare with the [answer](../answers/README.md#reproducing-a-defect).

## Summary

A reproduction has the exact input, the wrong result and the expected one. If it fails only sometimes, find the hidden input and fix it in the test.

## Navigation

[Guide](../../../README.md) · [Previous: Logs and Captured Output](../logs-and-captured-output/README.md) · [Next: Reducing the Failing Case](../reducing-the-case/README.md)
