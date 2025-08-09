from behave.fixture import use_fixture_by_tag
from selenium import webdriver
import os
from selenium.webdriver.common.keys import Keys
import time
from helpers.helper_web import get_browser


def before_all(context):
    # helper_func = get_browser(context.config.userdata.get('browser'))
    helper_func = get_browser(os.getenv("BROWSER", "chrome"))
    context.helper_func = helper_func


def after_all(context):
    context.helper_func.quit()
