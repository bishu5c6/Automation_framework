import os.path
from datetime import datetime

import pytest
from selenium import webdriver
import undetected_chromedriver as uc
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
@pytest.fixture()
def setup(browser):
    # options = uc.ChromeOptions()
    # driver = uc.Chrome(options=options, version_main=146)
    # driver.implicitly_wait(20)
    # return driver
    if browser == 'edge':
        driver = webdriver.Edge()
        print("Launching Edge browser")

    elif browser =='firefox':
        driver = webdriver.Firefox()
        print("Launching firefox browser")

    else:
        driver = webdriver.Chrome()
        print("----------Launching_chrome---------------")
    return driver


def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")

########Pytest and HTML reports ###################

# customizing reHTML Report
# It is hook for Adding Environment info to HTML Report
def pytest_configure(config):
    config._metadata['Project Name'] = 'Orange HRM'
    config._metadata['Module Name'] = 'Login Module'
    config._metadata['Tester Name'] = 'Biswanth'

# It is hook for delete/Modify Environment info to HTML Report
@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)

#specifying report folder location and save report with timestamp
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    config.option.htmlpath = os.path.abspath(os.curdir)+"\\reports\\"+datetime.now().strftime("%d-%m-%Y %H-%M-%S")+" .html"
    