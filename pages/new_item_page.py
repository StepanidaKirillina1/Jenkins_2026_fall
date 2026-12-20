from typing import Self

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import allure

from pages.base_page import BasePage
from pages.folder_configuration_page import FolderConfigurationPage
from pages.freestyle_configuration_page import FreestyleConfigurationPage
from pages.pipeline_configuration_page import PipelineConfigurationPage


class NewItemPage(BasePage):
    class Locators:
        NEW_ITEM_HEADER = (By.CSS_SELECTOR, ".jenkins-app-bar h1")

    def __init__(self, driver):
        super().__init__(driver)
        self.wait2.until(EC.visibility_of_element_located(self.Locators.NEW_ITEM_HEADER))

    @allure.step("Enter '{name}' into the New Item field")
    def set_item_name(self, name: str) -> Self:
        self.wait2.until(EC.visibility_of_element_located((By.ID, "name"))).send_keys(name)

        return self

    def select_freestyle_and_click_ok(self) -> FreestyleConfigurationPage:
        self.driver.find_element(By.CLASS_NAME, "hudson_model_FreeStyleProject").click()
        self.driver.find_element(By.ID, "ok-button").click()

        self.wait10.until(EC.presence_of_element_located((By.ID, "side-panel")))

        return FreestyleConfigurationPage(self.driver)

    def select_folder_and_click_ok(self) -> FolderConfigurationPage:
        self.driver.find_element(By.CLASS_NAME, "com_cloudbees_hudson_plugins_folder_Folder").click()

        ok_button = self.wait2.until(EC.presence_of_element_located((By.ID, "ok-button")))
        scroll_value = int(ok_button.rect["y"] + ok_button.rect["height"] / 2)

        ActionChains(self.driver).scroll_by_amount(0, scroll_value).perform()
        ok_button.click()

        return FolderConfigurationPage(self.driver)

    def select_pipeline_and_click_ok(self) -> PipelineConfigurationPage:
        self.driver.find_element(By.CLASS_NAME, "org_jenkinsci_plugins_workflow_job_WorkflowJob").click()
        self.wait2.until(EC.element_to_be_clickable((By.ID, "ok-button"))).click()

        # wait new page
        self.wait10.until(EC.presence_of_element_located((By.ID, "side-panel")))

        return PipelineConfigurationPage(self.driver)
      
    def click_duplicate_option(self) -> Self:
        duplicate_option = self.wait10.until(EC.visibility_of_element_located((By.ID, "duplicate-job")))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", duplicate_option)
        self.wait10.until(EC.element_to_be_clickable((By.ID, "duplicate-job"))).click()

        return self

    def is_duplicate_option_displayed(self) -> bool:
        return self.wait10.until(EC.visibility_of_element_located((By.ID, "duplicate-job"))).is_displayed()

    def is_from_field_displayed(self) -> bool:
        return self.wait10.until(EC.visibility_of_element_located((By.ID, "from"))).is_displayed()

    def select_pipeline(self) -> Self:
        self.driver.find_element(By.CLASS_NAME, "org_jenkinsci_plugins_workflow_job_WorkflowJob").click()

        return self

    @allure.step("Get the error message text")
    def get_error_name_message(self) -> str:

        return self.wait2.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[class = 'error']"))).text

    def is_error_message_displayed(self) -> bool:

        return self.wait2.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[class = 'error']"))).is_displayed()

    def is_ok_button_enabled(self) -> bool:
        ok_button = self.wait2.until(EC.presence_of_element_located((By.ID, "ok-button")))
        ActionChains(self.driver).scroll_to_element(ok_button).perform()

        return ok_button.is_enabled()

    @allure.step("Get the New Item header text")
    def get_new_item_header_text(self) -> str:
        return self.driver.find_element(*self.Locators.NEW_ITEM_HEADER).text
