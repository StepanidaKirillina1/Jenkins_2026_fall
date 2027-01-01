from pages.home_page import HomePage
from test_data import random_data


def test_create_folder(browser):
    folder_name = random_data.generate_project_name()

    actual_project_name = (HomePage(browser)
        .click_new_item_link()
        .set_item_name(folder_name)
        .select_folder_and_click_ok()
        .click_save_button()
        .get_project_name()
     )

    assert actual_project_name == folder_name

def test_create_nested_folder(browser):
    parent_folder_name = random_data.generate_project_name()
    nested_folder_name = random_data.generate_project_name()

    breadcrumbs_text = (HomePage(browser)
        .click_new_item_link()
        .set_item_name(parent_folder_name)
        .select_folder_and_click_ok()
        .click_save_button()
        .click_new_item_link()
        .set_item_name(nested_folder_name)
        .select_folder_and_click_ok()
        .click_save_button()
        .get_breadcrumbs_text()
    )

    assert parent_folder_name in breadcrumbs_text
    assert nested_folder_name in breadcrumbs_text

def test_folder_creation_from_home_page(browser):
    folder_name = random_data.generate_project_name()

    is_created_folder_displayed = (HomePage(browser)
        .click_new_item_link()
        .set_item_name(folder_name)
        .select_folder_and_click_ok()
        .click_save_button()
        .header.click_Jenkins_logo()
        .is_created_job_displayed()
    )

    assert is_created_folder_displayed
