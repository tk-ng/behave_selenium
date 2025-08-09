from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HelpFunc(object):
    __TIMEOUT = 10

    def __init__(self, driver):
        super(HelpFunc, self).__init__()
        self._driver_wait = WebDriverWait(driver, HelpFunc.__TIMEOUT)
        self._driver = driver

    def open(self, url):
        self._driver.get(url)

    def maximize(self):
        self._driver.maximize_window()

    def close(self):
        self._driver.close()

    def quit(self):
        self._driver.quit()

    # Helper functions

    def find_by_xpath(self, xpath):
        return self._driver_wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))

    def find_all_by_xpath(self, xpath):
        return self._driver_wait.until(EC.visibility_of_all_elements_located((By.XPATH, xpath)))

    def find_by_name(self, name):
        return self._driver_wait.until(EC.visibility_of_element_located((By.NAME, name)))

    def find_by_id(self, id):
        return self._driver_wait.until(EC.visibility_of_element_located((By.ID, id)))
