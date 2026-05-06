# data:2026/3/31
# file:bankstatementpage
# Author:Stella
from common.basepage import BasePage


class BankStatementPage(BasePage):
    MAIN_ACCOUNT_MAP = {
        'RMB': '人民币主账户',
        'CNY': '人民币主账户',
        'HKD': '港币主账户',
        'USD': '美元主账户',
    }

    def wait_for_close(self):
        self.log.info('等待获取流水弹窗关闭')
        getflowpage = self.get_element(self['get_bank_statement_page'])
        getflowpage.wait_for(state='hidden')
        self.log.info('获取流水弹窗已关闭')

    def select_main_account(self, currency):
        account_name = self.MAIN_ACCOUNT_MAP[currency]
        self.log.info(f'选择银行流水主账户，币种：{currency}，账户：{account_name}')
        self.click_element(self['main_count'])
        self.click_element(self['main_count_option'].format(account_name))

    def choose_today_range(self):
        self.log.info('选择银行流水日期范围：今天到今天')
        self.click_element(self['get_date'])
        self.page.keyboard.press('Enter')
        self.page.keyboard.press('Enter')

    def get_bank_statement_by_currency(self, currency):
        self.log.info(f'开始按币种获取银行流水，币种：{currency}')
        self.click_element(self['get_bank_statement'])
        self.select_main_account(currency)
        self.choose_today_range()
        self.click_element(self['get_data_btn'])
        self.wait_for_close()
        self.log.info(f'银行流水获取完成，币种：{currency}')

    def get_bank_statement_list(self, currency_list):
        self.log.info(f'开始批量获取银行流水，币种列表：{currency_list}')
        handled = []
        for currency in currency_list:
            if currency in handled:
                self.log.info(f'币种已处理，跳过重复拉取：{currency}')
                continue
            self.get_bank_statement_by_currency(currency)
            handled.append(currency)
        self.log.info(f'批量获取银行流水完成，已处理币种：{handled}')

    def get_bank_statement_fun(self):
        self.log.info('开始获取银行流水（兼容旧流程）')
        self.click_element(self['get_bank_statement'])
        self.click_element(self['main_count'])
        self.page.keyboard.press('ArrowDown')
        self.page.keyboard.press('ArrowDown')
        self.page.keyboard.press('Enter')
        self.click_element(self['get_date'])
        self.page.keyboard.press('Enter')
        self.page.keyboard.press('Enter')
        self.click_element(self['get_data_btn'])
        self.wait_for_close()
        self.log.info('银行流水获取完成（兼容旧流程）')
        # self.click_element(self['get_bank_statement'])
        # self.click_element(self['main_count'])
        # self.page.keyboard.press('ArrowDown')
        # self.page.keyboard.press('Enter')
        # self.click_element(self['get_date'])
        # self.page.keyboard.press('Enter')
        # self.page.keyboard.press('Enter')
        # self.click_element(self['get_data_btn'])
        # self.wait_for_close()
