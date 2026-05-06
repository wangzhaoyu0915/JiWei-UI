# data:2026/3/24
# file:businessConfigPage
# Author:Stella
import re
from time import sleep

from common.basepage import BasePage
from pageObjects.basicConfigPage.addBusinessPage import AddBusinessPage


class BusinessConfigPage(BasePage):
    def open_businessconfigpage(self):
        self.log.info('打开新增业务类型配置页面')
        self.click_element(self['add'])
        return AddBusinessPage()

    def get_treasury_handover_mode(self):
        """
        Read treasury handover mode from business config detail.
        Returns one of: '非税银行账户（前置）' / '非税银行账户（后置）'
        """
        self.log.info('读取涉案金上缴国库上缴模式')
        row = self.get_element(
            '//tr[td[1][contains(normalize-space(.),"涉案金上缴国库")]]'
        ).first
        row.wait_for(state='visible')
        row.hover()
        row.locator('xpath=.//a[1]').first.click(force=True)
        sleep(1)

        detail_text = self.page.locator('body').inner_text()
        matched_mode = re.search(r'非税(?:银行账户|缴款码)（(?:前置|后置)）', detail_text)
        mode = matched_mode.group(0) if matched_mode else ''
        self.log.info(f'读取到涉案金上缴国库上缴模式：{mode}')

        self.click_element('//button[contains(., "关") and contains(., "闭")]')
        return mode
