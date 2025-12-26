from playwright.sync_api import Page
import pytest


@pytest.mark.order(4)
@pytest.mark.smoke()
def test_launchIngTheURL(page: Page, sample):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    print("4thOrder")
    page.wait_for_timeout(3000)

@pytest.mark.order(2)
@pytest.mark.smoke()
def test_launchIngTheURL2(page: Page, sample):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    # print("hello")
    print("2thOrder")
    page.wait_for_timeout(3000)

@pytest.mark.order(1)
@pytest.mark.regression()
@pytest.mark.smoke()
def test_launchIngTheURL3(page: Page, sample):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.wait_for_timeout(3000)
    print("1thOrder")

@pytest.mark.order(3)
@pytest.mark.smoke()
def test_launchIngTheURL4(page: Page, sample):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    print("3rdOrder")
    page.wait_for_timeout(3000)