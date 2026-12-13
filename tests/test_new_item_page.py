import pytest
from pages.home_page import HomePage


def test_open_new_item_creation_page(browser):
    new_item_header_text = (
        HomePage(browser)
            .click_new_item_link()
            .get_new_item_header_text()
    )

    assert new_item_header_text == "New Item"

def test_ok_button_disabled_when_name_is_blank(browser):
    is_ok_button_enabled = (
        HomePage(browser)
            .click_new_item_link()
            .is_ok_button_enabled()
    )

    assert not is_ok_button_enabled

@pytest.mark.parametrize("unsupported_characters", ["?", "*", "/", "!", "%", "$", "&", ";", ":"])
def test_verify_error_message(browser, unsupported_characters):
    error_message = (
        HomePage(browser)
            .click_new_item_link()
            .set_item_name(unsupported_characters)
            .get_error_name_message()
    )

    assert error_message == f"‘{unsupported_characters}’ is an unsafe character"
