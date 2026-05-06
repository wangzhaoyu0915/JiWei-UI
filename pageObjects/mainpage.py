# data:2026/3/10
# file:mainpage
# Author:Stella
from common.basepage import BasePage
from pageObjects.bankstatementpage import BankStatementPage
from pageObjects.basicConfigPage.businessConfigPage import BusinessConfigPage
from pageObjects.caseManage.caseListPage import CaseListPage
from pageObjects.capitalManage.sheanjinPage import SheanjinPage
from time import sleep

class MainPage(BasePage):

    '''
    1、回首页
    '''
    def open_mainpage(self):
        self.log.info('返回首页')
        self.click_element(self['main'])
    '''
    登录成功后进入首页
    1.进入案件管理页
    '''
    def open_casemanagepage(self):
        self.log.info('进入案件管理页面')
        self.click_element(self['caseMM'])
        self.click_element(self['case_list'])
        return CaseListPage()


    '''
     3.进入涉案金账单页面
    '''

    def open_sheanjinpage(self):
        self.log.info('进入资金管理-涉案金账单页面')
        self.click_element(self['capital_MM'])
        self.click_element(self['capital_sheanjin'])

        return SheanjinPage()

    '''
    4.进入业务类型配置页面
    '''
    def open_businesspage(self):
        self.log.info('进入基础配置-业务类型配置页面')
        self.click_element(self['basic_config'])

        self.click_element(self['business_config'])

        return BusinessConfigPage()
    '''
    5.进入银行流水页
    '''
    def open_bankstatementpage(self):
        self.log.info('进入银行对账-银行流水页面')
        self.click_element(self['bank_MM'])
        self.click_element(self['bank_statement'])
        return BankStatementPage()
