import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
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

@pytest.mark.skip
def test_create_nested_folder(browser, wait10):

    parent_name = "ParentFolder2"
    child_name = "NestedFolder2"

    browser.find_element(By.CSS_SELECTOR, "a[href='/view/all/newJob']").click()
    browser.find_element(By.ID, "name").send_keys(parent_name)
    browser.find_element(By.XPATH, "//span[normalize-space()='Folder']").click()
    browser.find_element(By.ID, "ok-button").click()

    wait10.until(
        EC.visibility_of_element_located((By.NAME, "Submit"))
    )
    browser.find_element(By.NAME, "Submit").click()

    wait10.until(
        EC.text_to_be_present_in_element((By.TAG_NAME, "h1"), parent_name)
    )
    browser.find_element(By.XPATH, "//a[contains(@href, 'newJob')]").click()

    browser.find_element(By.ID, "name").send_keys(child_name)
    browser.find_element(By.XPATH, "//span[normalize-space()='Folder']").click()
    browser.find_element(By.ID, "ok-button").click()

    wait10.until(
        EC.visibility_of_element_located((By.NAME, "Submit"))
    )
    browser.find_element(By.NAME, "Submit").click()

    wait10.until(
        EC.presence_of_element_located((By.CLASS_NAME, "jenkins-breadcrumbs__list"))
    )
    breadcrumbs_text = browser.find_element(By.CLASS_NAME, "jenkins-breadcrumbs__list").text

    assert parent_name in breadcrumbs_text
    assert child_name in breadcrumbs_text