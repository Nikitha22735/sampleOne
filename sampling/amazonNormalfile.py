from playwright.sync_api import expect, Page

def launchAmazonPage(page: Page):
    page.goto("https://www.amazon.in/")
    searchBar = page.locator("input#twotabsearchtextbox")
    expect(searchBar).to_be_visible()

def hoverOnAccounts(page: Page):
    accnts = page.locator("//span[contains(text(),'Account & Lists')]")
    accnts.hover()

def clickOnSigInBtn(page: Page):
    signInBtn = page.locator("#nav-flyout-ya-signin")
    signInBtn.click()

def enterEmail(page: Page, id):
    emailid = page.locator("#ap_email_login")
    emailid.fill(id)

def clickOncontinueBtn(page:Page):
    continueBtn = page.locator("//input[@type='submit']")
    continueBtn.click()

def enterPw(page: Page, pw):
    passWord= page.locator("#ap_password")
    passWord.fill(pw)


def test_validLogin(page: Page):
    launchAmazonPage(page)
    hoverOnAccounts(page)
    clickOnSigInBtn(page)
    enterEmail(page, 'trainingplaywright@gmail.com')
    clickOncontinueBtn(page)
    enterPw(page, 'Welcome@02')
    clickOncontinueBtn(page)

def test_inValidLogin(page):
    launchAmazonPage(page)
    hoverOnAccounts(page)
    clickOnSigInBtn(page)
    enterEmail(page, 'trainingplaywright@gmail.com')
    clickOncontinueBtn(page)
    enterPw(page, 'Welcome@')
    clickOncontinueBtn(page)

