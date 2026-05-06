# data:2026/3/31
# file:casecommonfuns
# Author:Stella
from time import sleep

from pytest_assume.plugin import assume

from common.basepage import BasePage
from pageObjects.capitalManage.casebillhandlepage import CasebillHandlePage
from pageObjects.capitalManage.gaozhishuPage import GaozhishuPage


class CaseCommonFuns(BasePage):
    '''
    获取第一条资金账单
    '''

    def get_first_number(self):
        document_no = self.get_text(self['first_document_no'])
        self.log.info(f'获取第一条资金账单文书号：{document_no}')
        return document_no

    '''
    获取第一条交款账单的告知书
    '''

    def get_first_notice(self):
        self.log.info('开始打开第一条交款账单告知书')
        for i in range(5):
            if self.get_text(self['first_gaozhishu_button']).strip() == '告知书':
                # self.page.evaluate('window.scrollTo(window.scrollX + document.documentElement.scrollWidth, 0)')
                # self.click_element(self['first_gaozhishu_button']) # 找到元素了，但元素不可见
                gaozhishu_btn = self.get_element(self['first_gaozhishu_button'])
                # 强制修改元素 显示
                gaozhishu_btn.evaluate('element => { element.style.display = "block"; element.style.visibility = "visible"; }')
                # 使用 JavaScript 触发原生 click 事件
                gaozhishu_btn.evaluate('element => element.click()')
                self.log.info(f'第{i + 1}次检查后成功打开告知书')
                break
            else:
                self.log.warning(f'第{i + 1}次未找到告知书按钮，刷新涉案金账单页面')
                self.refresh_page()
        return GaozhishuPage()

    '''
    新增账单后，刷新一下页面，等待账单开户成功
    '''

    def refresh_page(self):
        self.log.info('刷新涉案金账单列表')
        sleep(5)
        self.click_element(self['reset_button'])

    '''
    获取第一条账单的金额
    '''
    def get_first_amount(self):
        amount = self.get_text(self['first_amount'])
        self.log.info(f'获取第一条资金账单金额：{amount}')
        return amount




