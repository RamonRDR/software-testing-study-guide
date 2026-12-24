# practice/m03/conftest/example/low/test_low.py
def test_low_stock_needs_cables(stock):
    assert stock.to_restock() == ["CAB-001"]
