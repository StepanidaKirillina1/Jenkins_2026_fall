from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class FolderPage(BasePage):
    class Locators:
        ADD_DESCRIPTION_LINK = (By.CSS_SELECTOR, "#description-link")


    def __init__(self, driver):
        super().__init__(driver)
        self.wait2.until(EC.visibility_of_element_located(self.Locators.ADD_DESCRIPTION_LINK))

    def get_configuration_description(self) -> str:
        return self.wait2.until(EC.visibility_of_element_located((By.ID, "view-message"))).text

    def click_new_item_link(self) -> 'NewItemPage':
        from pages.new_item_page import NewItemPage
        self.wait2.until(EC.element_to_be_clickable((By.LINK_TEXT, "New Item"))).click()

        return NewItemPage(self.driver)

    def get_project_name(self) -> str:
        return self.wait2.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#main-panel h1"))).text

    def get_breadcrumbs_text(self) -> str:
        return self.driver.find_element(By.ID, "breadcrumbs").text
