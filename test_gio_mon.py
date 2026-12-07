"""Bộ 4 test tự xây dựng theo đặc tả; không phải tệp gốc từ GitHub."""
import pytest
from gio_mon import Basket


def test_pop_mot_mon_va_gio_rong():
    basket = Basket(["A"])
    assert basket.pop() == "A"
    assert len(basket) == 0 and basket.items() == []
    assert basket._data == [None]
    assert basket.moves == basket.checks == 0
    with pytest.raises(IndexError, match="Chỉ số ngoài phạm vi phần tử"):
        basket.pop()
    assert basket.items() == [] and basket._data == [None]


def test_pop_dau_giua_cuoi_va_chi_so_am():
    basket = Basket(["A", "B", "C", "D", "E"])
    assert basket.pop(0) == "A"
    assert basket.items() == ["B", "C", "D", "E"]
    assert basket.moves == 4
    assert basket.pop(-2) == "D"
    assert basket.items() == ["B", "C", "E"]
    assert basket.moves == 5
    assert basket.pop() == "E"
    assert basket.items() == ["B", "C"]
    assert basket._data == ["B", "C", None, None, None]
    assert basket.moves == 5 and basket.checks == 0
    for index in (-3, 2, 99):
        with pytest.raises(IndexError, match="Chỉ số ngoài phạm vi phần tử"):
            basket.pop(index)
    assert len(basket) == 2 and basket.moves == 5


def test_remove_chi_xoa_lan_dau():
    for data, expected in [
        (["Trà đá", "Trà đá", "Bánh mì"], ["Trà đá", "Bánh mì"]),
        (["Trà đá", "Bánh mì", "Trà đá"], ["Bánh mì", "Trà đá"]),
    ]:
        basket = Basket(data)
        assert basket.remove("Trà đá") is None
        assert basket.items() == expected and len(basket) == 2
        assert basket._data == expected + [None]
        assert basket.checks == 1 and basket.moves == 2
    basket = Basket(["A", "B", "C"])
    basket.remove("C")
    assert basket.items() == ["A", "B"]
    assert basket._data == ["A", "B", None]
    assert basket.checks == 3 and basket.moves == 0


def test_remove_khong_tim_thay():
    basket = Basket(["Phở bò", "Chè"])
    with pytest.raises(ValueError) as error:
        basket.remove("Cơm tấm")
    assert str(error.value) == "không tìm thấy món"
    assert basket.items() == ["Phở bò", "Chè"] and len(basket) == 2
    assert basket.moves == 0 and basket.checks == 2
    empty = Basket()
    with pytest.raises(ValueError, match="không tìm thấy món"):
        empty.remove("A")
    assert empty.checks == empty.moves == 0
