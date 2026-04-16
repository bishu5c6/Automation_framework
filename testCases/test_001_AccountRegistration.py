import os.path

import pytest

from PageObjects.HomePage import HomePage
from PageObjects.AccountRegistrationPage import AccountRegistrationPage
from utilities import randomstring
from utilities.randomstring import random_string_generator
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen



class Test_001_AccountReg:

    # baseURL = "https://tutorialsninja.com/demo/"
    baseURL = ReadConfig.getApplicationURL() # get value from .ini file
    logger = LogGen.loggen()
    @pytest.mark.regression
    def test_account_reg(self,setup):
        self.logger.info("*******test_account_registration_started************")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.logger.info("Launching Application")
        self.driver.maximize_window()

        self.hp=HomePage(self.driver) #calling all the homepage drivers here
        self.logger.info("clicking Application")
        self.hp.clickMyAccount()
        self.hp.clickRegister()
        self.logger.info("Entering_mandatory_detaails_application Application")
        self.regpage=AccountRegistrationPage(self.driver)

        self.regpage.setFirstName("John")
        self.regpage.setLastName("Canedy")
        self.email=randomstring.random_string_generator() +'@gmail.com'
        self.regpage.setEmail(self.email)
        self.regpage.setTelephone("65656565")
        self.regpage.setPassword("abcxyz")
        self.regpage.setConfirmPassword("abcxyz")
        self.regpage.setPrivacyPolicy()
        self.regpage.clickContinue()
        self.confmsg=self.regpage.getconfirmationmsg()
        if self.confmsg=="Your Account Has Been Created!":
            assert True
            self.logger.info("Account Registration is passed")
            self.driver.close()
        else:
            self.driver.save_screenshot(os.path.abspath(os.curdir)+"\\screenshots\\" + "test_account_reg.png")
            self.driver.close()
            assert False
            self.logger.error("Account Registration is failed")
        self.logger.info("*******test_account_registration_ended************")
