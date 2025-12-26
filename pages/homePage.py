import pytest
from playwright.sync_api import Page, expect

class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.accnts = page.locator("//span[contains(text(),'Account & Lists')]")
        self.signInBtn = page.locator("#nav-flyout-ya-signin")
  
    def hoverOnAccounts(self):       
        self.accnts.hover()

    def clickOnSigInBtn(self): 
        self.accnts.wait_for()
        self.signInBtn.click()

        #tetsing
 