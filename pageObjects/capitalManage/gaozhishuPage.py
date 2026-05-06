# data:2026/3/27
# file:gaozhishuPage
# Author:Stella
from common.basepage import BasePage
from utils.random4num import Random4Num


class GaozhishuPage(BasePage):
    def _get_currency_account_no(self, currency):
        locator_map = {
            'RMB': 'receive_account_no_RMB',
            'HKD': 'receive_account_no_HKD',
            'USD': 'receive_account_no_USD',
            'EUR': 'receive_account_no_EUR',
        }
        locator_name = locator_map.get(currency)
        if not locator_name:
            return ''
        locator = self.locators.get(locator_name)
        if not locator:
            return ''
        text = self.get_text(locator)
        self.log.info(f'读取告知书收款账号，币种：{currency}，账号：{text.strip() if text else ""}')
        return text.strip() if text else ''

    def get_gaozhishu_list(self):
        self.log.info('开始读取告知书多币种缴款信息')
        receive_account = self.get_text(self['receive_account']).strip()
        pay_items = []
        for currency in ['RMB', 'HKD', 'USD', 'EUR']:
            account_no = self._get_currency_account_no(currency)
            if not account_no:
                continue
            pay_items.append({
                'currency': currency,
                'accountName': receive_account,
                'accountNo': account_no,
                'amount': Random4Num().retrunum(),
                'remark': '',
            })
            self.log.info(f'告知书缴款信息：币种={currency}，账户名={receive_account}，账号={account_no}')
        self.click_element(self['close_button'])
        self.log.info(f'告知书读取完成，缴款币种数量：{len(pay_items)}')
        return pay_items

    def get_gaozhishu_text(self):
        self.log.info('开始读取告知书人民币缴款信息')
        receive_account = self.get_text(self['receive_account'])
        receive_account_no = self._get_currency_account_no('RMB')
        amount = Random4Num().retrunum()
        self.click_element(self['close_button'])
        self.log.info(f'告知书人民币缴款信息读取完成，账户名={receive_account}，账号={receive_account_no}，金额={amount}')
        return receive_account,receive_account_no,amount
