from typing import Self

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

from selenium.webdriver.support import expected_conditions as EC

class FolderConfigurationPage(BasePage):
    class Locators:
        CONFIGURATION_SIDE_PANEL = (By.ID, "side-panel")
        PROJECT_DESCRIPTION = (By.NAME, "_.description")


    def __init__(self, driver):
        super().__init__(driver)
        self.wait2.until(EC.visibility_of_element_located(self.Locators.CONFIGURATION_SIDE_PANEL))

    def set_display_name(self, display_name: str) -> Self:
        self.driver.find_element(By.NAME, "_.displayNameOrNull").send_keys(display_name)

        return self

    def set_project_description(self, project_description: str) -> Self:
        self.driver.find_element(*self.Locators.PROJECT_DESCRIPTION).send_keys(project_description)

        return self

    def click_apply(self) -> Self:
        self.driver.find_element(By.XPATH, "//button[contains(text(), 'Apply')]").click()

        return self

    def click_save_button(self) -> 'FolderPage':
        from pages.folder_page import FolderPage

        save_button = self.wait2.until(EC.presence_of_element_located((By.NAME, "Submit")))
        scroll_value = int(save_button.rect["y"] + save_button.rect["height"] / 2)

        ActionChains(self.driver).scroll_by_amount(0, scroll_value).perform()
        save_button.click()

        return FolderPage(self.driver)
