# Asserções e exceções

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Formas de comparar um resultado com o valor esperado e de verificar que uma operação é recusada.

## `assert`

**Finalidade:** Verifica um resultado esperado. Quando falha, o pytest mostra os valores das partes da expressão. Uma vírgula depois da expressão acrescenta uma mensagem sua.

**Assinatura:** `assert expression`

**Exemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_receive_adds_units():
    assert receive(CABLE, 5).quantity == 15
```

**Aula:** [assert e o relatório de falha](../../modules/m01/assert-and-introspection/README.pt-BR.md)

## `is`

**Finalidade:** Verifica que o resultado é o próprio `True`, `False` ou `None`. Um simples `assert value` também aceita qualquer outro valor que conte como verdadeiro, como uma lista com itens.

**Assinatura:** `assert value is True`

**Exemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_a_product_at_the_reorder_point_needs_restock():
    cable = Product("CAB-001", "USB cable", quantity=4, reorder_point=4)
    assert needs_restock(cable) is True
```

**Aula:** [Ver um teste falhar](../../modules/m00/watching-a-test-fail/README.pt-BR.md)

## `==`

**Finalidade:** Compara coleções inteiras e mostra as diferenças. Listas também comparam a ordem. Quando a ordem não faz parte da regra, compare dicionários ou conjuntos.

**Assinatura:** `assert result == expected`

**Exemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_a_delivery_changes_one_quantity():
    stock = Stock([MOUSE, CABLE])
    stock.receive("CAB-001", 5)
    quantities = {product.sku: product.quantity for product in stock.products()}
    assert quantities == {"MOU-001": 3, "CAB-001": 15}
```

**Aula:** [Comparar números e coleções](../../modules/m01/comparing-values/README.pt-BR.md)

## `pytest.approx`

**Finalidade:** Compara números com fração usando uma tolerância, que por padrão é um milionésimo do valor esperado. Quantidades inteiras não precisam dela.

**Assinatura:** `pytest.approx(expected, rel=None, abs=None, nan_ok=False)`

**Exemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_days_left_for_a_fraction():
    assert days_left(CABLE, 0.1) == pytest.approx(100)
```

**Aula:** [Comparar números e coleções](../../modules/m01/comparing-values/README.pt-BR.md)

## `abs`

**Finalidade:** Define a maior diferença aceita, na unidade do valor. Um número grande demais esconde um defeito, por isso tire-o da regra.

**Assinatura:** `pytest.approx(expected, abs=tolerance)`

**Exemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_days_left_with_two_decimal_places():
    assert days_left(CABLE, 3) == pytest.approx(3.33, abs=0.01)
```

**Aula:** [Comparar números e coleções](../../modules/m01/comparing-values/README.pt-BR.md)

## `pytest.raises`

**Finalidade:** Verifica que o bloco lança esta exceção. Tipos derivados também são aceitos, por isso use o mais exato e deixe dentro do bloco só a chamada que deve falhar.

**Assinatura:** `pytest.raises(expected_exception, *, match=None, check=None)`

**Exemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_remove_refuses_more_than_the_stock():
    with pytest.raises(InsufficientStock):
        remove(CABLE, 11)
```

**Aula:** [Testar exceções](../../modules/m01/testing-exceptions/README.pt-BR.md), [Entradas inválidas e casos negativos](../../modules/m02/negative-cases/README.pt-BR.md)

## `match`

**Finalidade:** Exige que a mensagem corresponda a uma expressão regular, procurada em qualquer parte do texto. Sem o `$` final, este padrão também aceitaria "at least 10".

**Assinatura:** `pytest.raises(expected_exception, match=pattern)`

**Exemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_remove_says_which_value_is_wrong():
    with pytest.raises(ValueError, match="amount must be at least 1$"):
        remove(CABLE, 0)
```

**Aula:** [Testar exceções](../../modules/m01/testing-exceptions/README.pt-BR.md)

## `re.escape`

**Finalidade:** Faz o `match` ler um texto literalmente. Use quando a mensagem tem sinais como `.`, `(` ou `*`, que significam outra coisa em uma expressão regular.

**Assinatura:** `re.escape(pattern)`

**Exemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_load_names_the_broken_file(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("not a list", encoding="utf-8")
    with pytest.raises(ValueError, match=re.escape("stock.json is not a valid")):
        load(path)
```

**Aula:** [Testar exceções](../../modules/m01/testing-exceptions/README.pt-BR.md)

## `caught.value`

**Finalidade:** Dá a própria exceção, para verificar um detalhe que não está na mensagem. Leia-a depois do bloco: uma linha dentro do bloco, depois da chamada que falha, nunca é executada.

**Assinatura:** `with pytest.raises(expected_exception) as caught:`

**Exemplo:**

```python
# from practice/m10/assertions-and-exceptions/test_checks.py
def test_the_original_error_is_kept(tmp_path):
    path = tmp_path / "stock.json"
    path.write_text("{}", encoding="utf-8")
    with pytest.raises(ValueError) as caught:
        load(path)
    assert str(caught.value.__cause__) == "the file must contain a list of products"
```

**Aula:** [Testar exceções](../../modules/m01/testing-exceptions/README.pt-BR.md), [Ler um traceback](../../modules/m06/reading-tracebacks/README.pt-BR.md)

## Executar os exemplos

Todos os exemplos passam:

```text
$ python -m pytest -q practice/m10/assertions-and-exceptions
.........                                                                [100%]
9 passed in 0.02s
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Opções de configuração](../configuration-options/README.pt-BR.md) · [Próxima: Marcadores nativos](../built-in-markers/README.pt-BR.md)
