# Mid-level Mock Interview

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Level:** Mid-level

**How to use.** Reserve 45 minutes, with a clock and no other material. Do the stages in order, and stop each one when its time ends. If you can, ask a person to read the questions. Judge yourself only at the end.

`mock-mid` · Difficulty: medium

## Stage 1: Opening (5 minutes)

Tell me about a defect that was hard to find. How did you get to the cause, and what remained in the suite afterwards?

## Stage 2: Concepts (8 minutes)

Answer each question in two or three minutes. One: why use `monkeypatch.setenv` instead of writing to `os.environ` in the test? Two: what does `autospec=True` protect you from? Three: when do you open the debugger `pdb` instead of reading the traceback?

## Stage 3: Reading a test that fails (10 minutes)

`daily_alert` warns the buyer about the products to restock, once a day for each one. This test fails with `RuntimeError: set STOCKROOM_MAIL_HOST to send mail`, a message of the real `send_mail`. Explain why. Then look for the other problems, and write the test again.

```python
MOUSE = Product("MOU-001", "Mouse", quantity=3, reorder_point=5)


def test_alert():
    history = SqliteHistory(sqlite3.connect("alerts.db"))
    with patch("stockroom.mail.send_mail") as send_mail:
        daily_alert(Stock([MOUSE]), history)
    assert send_mail.called


# From stockroom/alerts.py:
#     from stockroom.mail import send_mail
#
#     def daily_alert(stock, history):
#         buyer = os.environ.get("STOCKROOM_BUYER", "buyer@example.com")
#
#         def send(subject, text):
#             send_mail(buyer, subject, text)
#
#         return notify(stock, send, history, date.today())
```

## Stage 4: Writing tests on paper (14 minutes)

Write the tests of this function on paper. You may use `Stock` and `Product` of Stockroom, where `stock.remove` raises `InsufficientStock` when there are not enough units. Begin with a list of cases, and only then write code.

```python
def remove_and_warn(stock, sku, amount, send):
    """Take units from one product, and warn when it becomes low.

    send receives the SKU. It is called only when this removal takes the
    product from above its reorder point to the point or below it.
    When send raises OSError, the units stay out of the stock.
    A refused removal warns nobody.
    Return True if a warning was delivered, and False if not.
    """
```

## Stage 5: A situation at work (5 minutes)

It is Friday afternoon. A colleague corrected a defect in one line and wants to deliver it without a test: "I checked it by hand, and the client is waiting." What do you say and do?

## Stage 6: Your questions (3 minutes)

What do you want to know about our tests and our way of working?

## Navigation

[Guide](../../../README.md) · [Answers](answers/README.md)
