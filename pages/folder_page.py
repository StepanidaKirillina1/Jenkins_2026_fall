from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class FolderPage(BasePage):
    class Locators:
        ADD_DESCRIPTION_LINK = (By.CSS_SELECTOR, "#description-link")
        FOLDER_DESCRIPTION_TEXTAREA = (By.ID, "description-textarea")
        SAVE_BUTTON = (By.CSS_SELECTOR, "[data-id='ok']")
        CONFIGURATION_DESCRIPTION_MESSAGE = (By.ID, "view-message")
        FOLDER_DESCRIPTION_CONTENT = (By.ID, "description-content")


    def __init__(self, driver):
        super().__init__(driver)
        self.wait2.until(EC.visibility_of_element_located(self.Locators.ADD_DESCRIPTION_LINK))

    def get_configuration_description(self) -> str:
        return self.wait2.until(EC.visibility_of_element_located(self.Locators.CONFIGURATION_DESCRIPTION_MESSAGE)).text

    def get_folder_description(self) -> str:
        return self.wait2.until(EC.visibility_of_element_located(self.Locators.FOLDER_DESCRIPTION_CONTENT)).text

    def click_new_item_link(self) -> 'NewItemPage':
        from pages.new_item_page import NewItemPage
        self.wait2.until(EC.element_to_be_clickable((By.LINK_TEXT, "New Item"))).click()

        return NewItemPage(self.driver)

    def get_project_name(self) -> str:
        return self.wait2.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#main-panel h1"))).text

    def get_breadcrumbs_text(self) -> str:
        return self.driver.find_element(By.ID, "breadcrumbs").text

    def click_add_description_link(self):
        self.driver.find_element(*self.Locators.ADD_DESCRIPTION_LINK).click()
        return self

    def set_folder_description(self, folder_description):
        self.driver.find_element(*self.Locators.FOLDER_DESCRIPTION_TEXTAREA).send_keys(folder_description)
        return self

    def click_save_button(self):
        self.driver.find_element(*self.Locators.SAVE_BUTTON).click()
        return self
