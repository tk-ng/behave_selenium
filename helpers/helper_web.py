from selenium import webdriver
from selenium.webdriver import ChromeOptions
from helpers.helper_base import HelpFunc


def get_browser(browser):
    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--headless=new")
        return HelpFunc(webdriver.Chrome(options=options))

    elif browser == "safari":
        return HelpFunc(webdriver.Safari())
