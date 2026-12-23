# practice/m03/setup-and-cleanup/example/test_close_in_test.py
class Scanner:
    """The only barcode scanner of the stockroom: one user at a time."""

    in_use = False

    def open(self):
        if Scanner.in_use:
            raise RuntimeError("the scanner is in use")
        Scanner.in_use = True

    def close(self):
        Scanner.in_use = False

    def read(self, label):
        return label.strip().upper()


def test_read_removes_spaces():
    scanner = Scanner()
    scanner.open()
    code = scanner.read(" CAB-001 ")
    # Wrong on purpose: the lesson uses this failure.
    assert len(code) == 8
    scanner.close()


def test_read_uses_capital_letters():
    scanner = Scanner()
    scanner.open()
    assert scanner.read("cab-001") == "CAB-001"
    scanner.close()
