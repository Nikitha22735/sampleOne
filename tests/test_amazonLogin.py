from pages.amazonLoginPage import loginPage
from pages.homePage import HomePage
from playwright.sync_api import Page
from utils.readingJson import getJsonValues
import pytest
import json
credentialsjsonFile = "data\credentials.json"



@pytest.mark.order(2)
def test_validLogin(page: Page):
    homePageFunctions = HomePage(page)
    loginPageFunctions = loginPage(page)
    loginPageFunctions.launchAmazonPage()
    homePageFunctions.hoverOnAccounts()
    homePageFunctions.clickOnSigInBtn()
    loginPageFunctions.enterEmail('trainingplaywright@gmail.com')
    loginPageFunctions.clickOncontinueBtn()
    loginPageFunctions.enterPw('Welcome@02')
    loginPageFunctions.clickOncontinueBtn()

@pytest.mark.order(1)
def test_inValidLogin(page):
    loginPageFunctions = loginPage(page)
    loginPageFunctions.launchAmazonPage()
    loginPageFunctions.hoverOnAccounts()
    loginPageFunctions.clickOnSigInBtn()
    loginPageFunctions.enterEmail('trainingplaywright@gmail.com')
    loginPageFunctions.clickOncontinueBtn()
    loginPageFunctions.enterPw('Welcome@')
    loginPageFunctions.clickOncontinueBtn()
