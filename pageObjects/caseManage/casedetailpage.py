# data:2026/4/14
# file:casedetailpage
# Author:Stella
from time import sleep

from common.basepage import BasePage
from pageObjects.capitalManage.casebillhandlepage import CasebillHandlePage


class CaseDetailPage(BasePage):
    def open_casebillhandlepage(self):
        self.log.info('从案件详情页进入涉案款处置页面')
        sleep(1)
        self.click_element(self['handle_button'])
        return CasebillHandlePage()
