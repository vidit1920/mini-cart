import pytest

from shop.cart import Cart


def test_checkout_without_coupon():
    cart = Cart()
    cart.add("Mouse", 500, 2)
    assert cart.checkout() == 1000


def test_save10_on_small_order():
    cart = Cart()
    cart.add("Notebook", 100)
    assert cart.checkout("SAVE10") == 90


def test_save10_on_large_order():
    cart = Cart()
    cart.add("Keyboard", 2000)
    assert cart.checkout("SAVE10") == 1800


def test_unknown_coupon_is_rejected():
    cart = Cart()
    cart.add("Mouse", 500)
    with pytest.raises(ValueError):
        cart.checkout("FREE100")
