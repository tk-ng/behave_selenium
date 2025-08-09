# Python Behave testing example for Selenium test automation


from behave import *


@given('I go to 4davanceboy to add item')
def step(context):
    context.helper_func.open('https://lambdatest.github.io/sample-todo-app/')
    context.helper_func.maximize()


@then('I Click on first checkbox and second checkbox')
def click_on_checkbox_one(context):
    context.helper_func.find_by_name('li1').click()
    context.helper_func.find_by_name('li2').click()


@when('I enter item to add')
def enter_item_name(context):
    context.helper_func.find_by_id('sampletodotext').send_keys(
        "Yey, Let's add it to list")


@when('I click add button')
def click_on_add_button(context):
    context.helper_func.find_by_id('addbutton').click()


@then('I should verify the added item')
def see_login_message(context):
    added_item = context.helper_func.find_all_by_xpath(
        "//span[@class='done-false']")

    added_item_text = [item.text for item in added_item]

    if "Yey, Let's add it to list" in added_item_text:
        assert True
    else:
        assert False
