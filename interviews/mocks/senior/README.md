# Senior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Senior

**How to use.** Reserve 60 minutes, with a clock and no other material. Do the stages in order, and stop each one when its time ends. If you can, ask a person to read the questions. Judge yourself only at the end.

`mock-senior` · Difficulty: hard

## Stage 1: Opening (5 minutes)

Tell me about a decision on tests that you would take in another way today. What did you learn from it?

## Stage 2: Concepts (10 minutes)

Answer each question in about three minutes. One: a planted defect survives the suite. Do you always write a new test? Two: a test passes with the whole suite and fails when it runs alone. What does this tell you, and what do you look for? Three: a characterization test and a regression test look the same in the code. What is the difference?

## Stage 3: Review of a pull request (15 minutes)

A person who joined two weeks ago opens this pull request. The tests pass, and the coverage of `transfer` is 100%. `Stock.receive` raises `UnknownProduct` when the SKU is not in the stock, and `Stock.remove` raises `InsufficientStock` when there are not enough units. Write the comments that you would leave. Include a test that shows the most serious problem.

```python
def transfer(source, target, sku, amount):
    """Move units of one product to another stock, all of them or none."""
    target.receive(sku, amount)
    source.remove(sku, amount)


def cables(quantity):
    return Stock([Product("CAB-001", "USB cable", quantity=quantity, reorder_point=4)])


def test_transfer():
    source, target = cables(10), cables(2)
    transfer(source, target, "CAB-001", 3)
    assert source.get("CAB-001").quantity == 7
    assert target.get("CAB-001").quantity == 5


def test_transfer_too_many():
    source, target = cables(10), cables(2)
    with pytest.raises(InsufficientStock):
        transfer(source, target, "CAB-001", 11)
    assert source.get("CAB-001").quantity == 10
```

## Stage 4: Writing tests on paper (15 minutes)

This function writes the list for the person who collects the products. Each item is a pair of SKU and quantity. It has no tests and no written rule, and next week you must change the format of the first part. Write on paper the tests that you want before you touch it, and say what you would ask the people who use the list.

```python
def pick_text(items, urgent=0):
    t = ""
    n = 0
    for sku, q in items:
        if q <= 0:
            continue
        n = n + 1
        t = t + sku[4:] + ":" + str(q)
        if urgent and q > 10:
            t = t + "!"
        t = t + ";"
    if n > 3:
        return str(n) + " lines|" + t
    return t
```

## Stage 5: A situation at work (10 minutes)

On Monday, a shop discovers that 40 products of Friday's import are not in the stock, and no message was shown. The suite was green, with 95% coverage. The director asks you two things: why did the tests not see this, and what will change? What do you do first, and what do you answer?

## Stage 6: Your questions (5 minutes)

What do you need to know about us to decide whether you want this work?

## Navigation

[Guide](../../../README.md) · [Answers](answers/README.md)
