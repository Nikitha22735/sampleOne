from playwright.sync_api import expect, Page

class loginPage:
    def __init__(self, page: Page):
        self.page = page
        self.emailid = page.locator("#ap_email_login")
        self.searchBar = page.locator("input#twotabsearchtextbox")
        self.continueBtn = page.locator("//input[@type='submit']")
        self.passWord= page.locator("#ap_password")

    def launchAmazonPage(self):
        self.page.goto("https://www.amazon.in/")      
        expect(self.searchBar).to_be_visible()

    def enterEmail(self, id):      
        self.emailid.fill(id)

    def clickOncontinueBtn(self):
        self.continueBtn.click()

    def enterPw(self, pw):
        self.passWord.fill(pw)



