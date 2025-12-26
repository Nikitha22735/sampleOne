from playwright.sync_api import expect, Page
from sampling.sample import onj1



def test_validLogin(page):
    obj = onj1(page)
    obj.launchAmazonPage()
    obj.hoverOnAccounts()
    obj.clickOnSigInBtn()
    obj.enterEmail('trainingplaywright@gmail.com')
    obj.clickOncontinueBtn()
    obj.enterPw('Welcome@02')
    obj.clickOncontinueBtn()

# def test_inValidLogin(page):
#     obj.launchAmazonPage(page)
#     obj.hoverOnAccounts(page)
#     obj.clickOnSigInBtn(page)
#     obj.enterEmail(page, 'trainingplaywright@gmail.com')
#     obj.clickOncontinueBtn(page)
#     obj.enterPw(page, 'Welcome@')
#     obj.clickOncontinueBtn(page)

