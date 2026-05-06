from time import sleep

from common.basepage import BasePage
# data:2026/3/20
# file:addCasePage
# Author:Stella

class AddCasePage(BasePage):

    def select_dropdown_option(self, trigger_locator, option_text, retry_times=3, reopen_on_empty=False):
        """选择异步加载的下拉选项；无数据时重新展开下拉重试。"""
        self.log.info(f'选择下拉选项：{option_text}')
        option_locator = self['visible_select_option'].format(option_text)

        for index in range(retry_times):
            self.click_element(trigger_locator)
            self.page.wait_for_timeout(500)
            option = self.page.locator(option_locator)
            if reopen_on_empty and self.page.locator(self['empty_select_dropdown']).count() > 0:
                self.log.warning(f'下拉选项“{option_text}”无数据，准备取消并重新进入新增案件页面')
                self.page.keyboard.press('Escape')
                return False
            try:
                option.first.wait_for(state='visible', timeout=3000)
                option.first.click()
                self.log.info(f'下拉选项选择成功：{option_text}')
                return True
            except Exception:
                # 下拉数据偶发未加载时，关闭后重新展开触发接口/渲染。
                self.log.warning(f'第{index + 1}次未加载到下拉选项：{option_text}')
                self.page.keyboard.press('Escape')
                self.page.wait_for_timeout(1000)

        dropdown_text = ''
        dropdown = self.page.locator(self['visible_select_dropdown'])
        if dropdown.count() > 0:
            dropdown_text = dropdown.first.inner_text()
        if reopen_on_empty:
            self.log.warning(f'下拉选项“{option_text}”重试后仍未加载，当前下拉内容：{dropdown_text}')
            return False
        self.log.error(f'下拉选项“{option_text}”未加载出来，当前下拉内容：{dropdown_text}')
        raise AssertionError(f'下拉选项“{option_text}”未加载出来，当前下拉内容：{dropdown_text}')

    def reopen_add_case_page(self):
        """取消当前新增页并重新进入手动新增案件页面。"""
        self.log.warning('取消当前新增案件页面，并重新点击“手动新增案件”')
        self.click_element(self['cancel_button'])
        self.page.wait_for_timeout(1000)
        self.click_element(self['reopen_add_case'])
        self.page.wait_for_timeout(2000)

    def add_case(self,caseno,case_detail, retry_times=2):
        for index in range(retry_times):
            self.log.info(f'开始新增案件，第{index + 1}次尝试，案件代号：{caseno}')
            self.input_text(self['case_number'],caseno)
            self.select_dropdown_option(self['case_nature'], '违纪')
            status_ok = self.select_dropdown_option(self['case_status'], '在办', reopen_on_empty=True)
            if not status_ok:
                if index < retry_times - 1:
                    self.reopen_add_case_page()
                    continue
                raise AssertionError('案件状态下拉无数据，重新进入新增案件页面后仍未加载成功')
            self.input_text(self['case_detail'],case_detail)
            self.click_element(self['add'])
            self.log.info(f'新增案件已提交，案件代号：{caseno}')
            return
        raise AssertionError('新增案件失败：已达到最大重试次数')

    def add_case_old(self,caseno,case_detail):
        self.input_text(self['case_number'],caseno)
        self.select_dropdown_option(self['case_nature'], '违纪')
        self.select_dropdown_option(self['case_status'], '在办')
        self.input_text(self['case_detail'],case_detail)
        self.click_element(self['add'])


