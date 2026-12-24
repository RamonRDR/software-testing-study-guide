# Junior Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Junior

**How to use.** Reserve 30 minutes, with a clock and no other material. Do the stages in order, and stop each one when its time ends. If you can, ask a person to read the questions. Judge yourself only at the end.

`mock-junior` · Difficulty: medium

## Stage 1: Opening (3 minutes)

Tell me about one test that you wrote, at work or while you were studying. Which rule did it check, and which mistake would it find?

## Stage 2: Concepts (6 minutes)

Answer each question in about two minutes. One: in a pytest report, what is the difference between `F` and `E`? Two: what is the difference between `skip` and `xfail`? Three: a function refuses an invalid order with the right error. What else can be wrong?

## Stage 3: Reading a test (7 minutes)

`to_restock` returns, in order, the SKUs of the products at or below their reorder point. This test passes. Find at least three problems, and say or write how you would improve it.

```python
def test_stock():
    stock = Stock()
    stock.add(Product("CAB-001", "USB cable", quantity=10, reorder_point=4))
    stock.add(Product("MOU-001", "Mouse", quantity=5, reorder_point=5))
    result = stock.to_restock()
    assert "MOU-001" in result
    stock.receive("MOU-001", 1)
    assert stock.to_restock() == []
    stock.remove("CAB-001", 5)
    assert len(stock.to_restock()) == 0
```

## Stage 4: Writing tests on paper (9 minutes)

The body of this function is ready, but you cannot see it. Write its tests on paper. Say aloud why you chose each value.

```python
def shelf(weight):
    """Return the shelf for a box, by its weight in whole kilograms.

    Up to 5 kg: "top". Up to 20 kg: "middle". Heavier: "floor".
    A weight below 1 raises ValueError.
    """
```

## Stage 5: Your questions (5 minutes)

What would you like to ask us about how we work with tests?

## Navigation

[Guide](../../../README.md) · [Answers](answers/README.md)
