# data:2026/3/10
# file:caseManagePage
# Author:Stella
from common.basepage import BasePage
from pageObjects.caseManage.addCasePage import AddCasePage
from time import sleep

from pageObjects.caseManage.casedetailpage import CaseDetailPage


class CaseListPage(BasePage):
    # # 进入案件列表页面
    # def open_caselistpage(self):
    #     self.click_element(self['caseMM'])
    #     self.click_element(self['case_list'])
    #     return CaseListPage()

    # 进入新增案件页面
    def add_casepage(self):
        self.log.info('点击手动新增案件按钮')
        self.click_element(self['add_case'])
        sleep(2) # 新增案件时，等待一下页面加载，不然会获取案件列表页的案件编号和案件名称，打开新增案件页面时，案件编号和案件名称会为空
        return AddCasePage()

    # 获取第一个案件的案件编号
    def get_first_case_number(self):
        case_no = self.get_text(self['first_case_no'])
        self.log.info(f'获取列表第一条案件编号：{case_no}')
        return case_no

    # 进入第一个案件的详情页
    def open_first_case_detail(self):
        self.log.info('打开第一条案件详情页')
        self.click_element(self['first_case_detail'])
        sleep(2)
        return CaseDetailPage()
