# practice/m03/conftest/example/test_full.py
def test_full_stock_needs_nothing(stock):
    assert stock.to_restock() == []
