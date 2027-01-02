from selenium.webdriver.common.by import By

from pages.components.base_component import BaseComponent
from selenium.webdriver.support import expected_conditions as EC


class HeaderComponent(BaseComponent):
    class Locators:
        JENKINS_LOGO = (By.CSS_SELECTOR, "a.app-jenkins-logo")
        HOME_PAGE_TABLE = (By.ID, "projectstatus")

    def click_Jenkins_logo(self) -> "HomePage":
        from pages.home_page import HomePage

        self.wait2.until(EC.element_to_be_clickable(self.Locators.JENKINS_LOGO)).click()
        self.wait2.until(EC.visibility_of_element_located(self.Locators.HOME_PAGE_TABLE))

        return HomePage(self.driver)
