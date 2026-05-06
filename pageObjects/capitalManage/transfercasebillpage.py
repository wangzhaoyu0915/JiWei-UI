# data:2026/4/23
# file:transfercasebillpage
# Author:Codex
from common.basepage import BasePage
from time import sleep
from decimal import Decimal, ROUND_HALF_UP
import re


class TransferCasebillPage(BasePage):
    HANDLE_TYPE = '\u6d89\u6848\u91d1\u79fb\u4ea4'
    HANDLE_FUN = '\u79fb\u4ea4\u53f8\u6cd5\u673a\u5173'
    REFUND_TYPE = '\u6d89\u6848\u91d1\u53d1\u8fd8'
    REFUND_FUN = '\u9000\u8d54\u4e2a\u4eba'

    STEP_HANDLE_TYPE = '//*[@title="\u5904\u7f6e\u7c7b\u578b"]/parent::div/following-sibling::div[1]'
    STEP_HANDLE_FUN = '//*[@title="\u5904\u7f6e\u65b9\u5f0f"]/parent::div/following-sibling::div[1]'
    STEP_OPTION = '//li[normalize-space(text())="{}"]'
    STEP_NEXT = '//*[text()="\u4e0b\u4e00\u6b65"]'
    AMOUNT_DIALOG_INPUT = '.ant-modal input'
    AMOUNT_DIALOG_CONFIRM = '.ant-modal-footer button:nth-of-type(2)'

    UNIT_NAME = '//*[@title="\u5355\u4f4d\u540d\u79f0"]/parent::div/following-sibling::div[1]//input'
    UNIT_TYPE = '//*[@title="\u5355\u4f4d\u7c7b\u578b"]/parent::div/following-sibling::div[1]'
    CONTACT_NAME = '//*[@title="\u8054\u7cfb\u4eba\u59d3\u540d"]/parent::div/following-sibling::div[1]//input'
    CONTACT_MOBILE = '//*[@title="\u8054\u7cfb\u4eba\u624b\u673a\u53f7"]/parent::div/following-sibling::div[1]//input'
    ACCOUNT_NAME = '//*[@title="\u8d26\u6237\u540d\u79f0"]/parent::div/following-sibling::div[1]//input'
    ACCOUNT_NO = '//*[@title="\u6536\u6b3e\u5361\u53f7"]/parent::div/following-sibling::div[1]//input'
    BANK = '//*[@title="\u94f6\u884c"]/parent::div/following-sibling::div[1]'
    DEPOSIT_BANK = '//*[@title="\u5f00\u6237\u884c"]/parent::div/following-sibling::div[1]//span[@class="ant-select-arrow"]'
    DEPOSIT_BANK_INPUT = '//*[@title="\u5f00\u6237\u884c"]/parent::div/following-sibling::div[1]//input'
    REMARK = '//*[@title="\u5907\u6ce8"]/parent::div/following-sibling::div[1]//input'

    FOREIGN_REFUND_ACCOUNT_NO = '//*[@title="\u6536\u6b3e\u8d26\u53f7"]/parent::div/following-sibling::div[1]//input'
    FOREIGN_REFUND_BANK = '//*[@title="\u6536\u6b3e\u94f6\u884c"]/parent::div/following-sibling::div[1]'
    FOREIGN_REFUND_COUNTRY = '//*[@title="\u56fd\u5bb6/\u5730\u533a"]/parent::div/following-sibling::div[1]'
    FOREIGN_REFUND_ADDRESS = '//*[@title="\u6536\u6b3e\u4eba\u5730\u5740"]/parent::div/following-sibling::div[1]//input'

    CURRENCY_LABEL_MAP = {
        'RMB': '\u4eba\u6c11\u5e01',
        'CNY': '\u4eba\u6c11\u5e01',
        '\u4eba\u6c11\u5e01': '\u4eba\u6c11\u5e01',
        'USD': '\u7f8e\u5143',
        '\u7f8e\u5143': '\u7f8e\u5143',
        'HKD': '\u6e2f\u5e01',
        '\u6e2f\u5e01': '\u6e2f\u5e01',
    }

    def wait_step_one_ready(self):
        """Wait until step one can be operated."""
        self.get_element(self.STEP_HANDLE_TYPE).wait_for(state='visible')

    def wait_step_two_ready(self):
        """Wait until the step two transfer form is visible."""
        self.page.get_by_text('\u5408\u8ba1\u79fb\u4ea4\u91d1\u989d').wait_for(state='visible')

    def wait_refund_step_two_ready(self):
        """Wait until the step two refund form is visible."""
        self.page.get_by_text('\u5408\u8ba1\u9000\u8fd8\u91d1\u989d').wait_for(state='visible')

    def select_handle_type(self, handle_type=HANDLE_TYPE):
        """Select the disposal type on step one."""
        self.click_element(self.STEP_HANDLE_TYPE)
        self.click_element(self.STEP_OPTION.format(handle_type))

    def select_handle_fun(self, handle_fun=HANDLE_FUN):
        """Select the disposal mode on step one."""
        self.click_element(self.STEP_HANDLE_FUN)
        self.click_element(self.STEP_OPTION.format(handle_fun))

    def go_to_transfer_form(self, handle_type=HANDLE_TYPE, handle_fun=HANDLE_FUN):
        """Complete step one and enter the transfer form."""
        self.wait_step_one_ready()
        self.select_handle_type(handle_type)
        self.select_handle_fun(handle_fun)
        self.click_element(self.STEP_NEXT)
        self.wait_step_two_ready()
        return self

    def go_to_refund_form(self, handle_fun=REFUND_FUN):
        """Complete step one for the refund flow and enter step two."""
        self.wait_step_one_ready()
        self.select_handle_type(self.REFUND_TYPE)
        self.select_handle_fun(handle_fun)
        self.click_element(self.STEP_NEXT)
        self.wait_refund_step_two_ready()
        return self

    def get_currency_row(self, currency):
        """Return the table row for the target currency."""
        currency_label = self.CURRENCY_LABEL_MAP.get(currency, currency)
        return self.get_element(f'//tr[td[3][contains(normalize-space(.),"{currency_label}")]]')

    def has_currency_row(self, currency):
        """Return whether the current disposal table contains the target currency."""
        return self.get_currency_row(currency).count() > 0

    def select_currency_row(self, currency):
        """Select one currency row. Refund can only process one currency each time."""
        row = self.get_currency_row(currency)
        row.locator('input.ant-radio-input').click(force=True)
        return self

    def get_amount_input(self, currency):
        """Return the principal amount input for the target currency row."""
        return self.get_currency_row(currency).locator('input.ant-input-number-input').nth(0)

    def get_pending_amount(self, currency):
        """Read the pending disposable amount for one currency row."""
        pending_text = self.get_currency_row(currency).locator('td').nth(6).text_content() or '0'
        matched_amount = re.search(r'\d+(?:\.\d+)?', pending_text)
        return Decimal(matched_amount.group(0) if matched_amount else '0')

    def resolve_transfer_amount(self, currency, amount):
        """Resolve full/part keywords to a concrete amount."""
        if isinstance(amount, str):
            amount_key = amount.strip().lower()
            pending_amount = self.get_pending_amount(currency)
            if amount_key == 'full':
                real_amount = f'{pending_amount.quantize(Decimal("0.00"), rounding=ROUND_HALF_UP)}'
                self.log.info(f'币种{currency}按full处置，待处置金额：{pending_amount}，实际填写：{real_amount}')
                return real_amount
            if amount_key == 'part':
                half_amount = (pending_amount / Decimal('2')).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
                self.log.info(f'币种{currency}按part处置，待处置金额：{pending_amount}，实际填写：{half_amount}')
                return f'{half_amount}'
        return str(amount)

    def set_transfer_amount(self, currency, amount):
        """Fill the transfer amount for one currency."""
        real_amount = self.resolve_transfer_amount(currency, amount)
        self.log.info(f'填写处置金额，币种：{currency}，传入金额：{amount}，实际金额：{real_amount}')
        amount_input = self.get_amount_input(currency)
        amount_input.wait_for(state='visible')
        amount_input.click()
        self.input_text(self.AMOUNT_DIALOG_INPUT, real_amount)
        self.click_element(self.AMOUNT_DIALOG_CONFIRM)
        self.page.locator('.ant-modal-wrap').wait_for(state='hidden')

    def set_transfer_amounts(self, currency_amounts):
        """Fill transfer amounts for each currency in order."""
        for currency, amount in currency_amounts.items():
            self.set_transfer_amount(currency, amount)
        return self

    def choose_unit_type(self, unit_type):
        """Select the receiver unit type."""
        self.get_element(self.UNIT_TYPE).click(force=True)
        self.page.keyboard.press('ArrowDown')
        self.page.keyboard.press('Enter')

    def choose_bank(self, bank_name):
        """Search and select the receiver bank."""
        self.get_element(self.BANK).click(force=True)
        self.page.keyboard.type(bank_name)
        self.page.keyboard.press('ArrowDown')
        self.page.keyboard.press('Enter')

    def is_foreign_currency(self, currency):
        """Return whether the refund should use the foreign-currency form."""
        return currency not in ('RMB', 'CNY', '\u4eba\u6c11\u5e01')

    def choose_search_select(self, field_locator, keyword=''):
        """Open a searchable select, then choose one option with keyboard."""
        self.get_element(field_locator).click(force=True)
        sleep(1)
        if keyword:
            self.page.keyboard.type(keyword)
            sleep(1)
        self.page.keyboard.press('ArrowDown')
        sleep(1)
        self.page.keyboard.press('Enter')

    def choose_refund_country(self, country_name='\u4e2d\u56fd'):
        """Choose one country/region for the foreign refund flow."""
        self.choose_search_select(self.FOREIGN_REFUND_COUNTRY, country_name)

    def fill_foreign_refund_receiver_info(self, receiver_info):
        """Fill receiver account information for a foreign-currency refund."""
        self.input_text(self.ACCOUNT_NAME, receiver_info['account_name'])
        self.input_text(self.FOREIGN_REFUND_ACCOUNT_NO, receiver_info.get('foreign_account_no', receiver_info['account_no']))
        self.choose_search_select(self.FOREIGN_REFUND_BANK, receiver_info.get('foreign_bank_name', receiver_info['bank_name']))
        self.choose_refund_country(receiver_info.get('country_region', '\u4e2d\u56fd'))
        self.input_text(self.FOREIGN_REFUND_ADDRESS, receiver_info.get('address', '\u4e2d\u56fd\u4e0a\u6d77\u81ea\u52a8\u5316\u6d4b\u8bd5\u5730\u5740'))
        self.input_text(self.REMARK, receiver_info.get('remark', ''))
        return self

    def fill_receiver_info(self, receiver_info):
        """Fill unit, contact and receiver account information."""
        self.input_text(self.UNIT_NAME, receiver_info['unit_name'])
        self.choose_unit_type(receiver_info['unit_type'])
        self.input_text(self.CONTACT_NAME, receiver_info['contact_name'])
        self.input_text(self.CONTACT_MOBILE, receiver_info['contact_mobile'])
        self.input_text(self.ACCOUNT_NAME, receiver_info['account_name'])
        self.input_text(self.ACCOUNT_NO, receiver_info['account_no'])
        sleep(1)
        self.choose_bank(receiver_info['bank_name'])
        self.click_element(self.DEPOSIT_BANK)
        sleep(1)
        self.input_text(self.DEPOSIT_BANK_INPUT, '\u67b6\u677e')
        sleep(1)
        self.page.keyboard.press('ArrowDown')
        sleep(1)
        self.page.keyboard.press('Enter')
        self.input_text(self.REMARK, receiver_info.get('remark', ''))
        return self

    def fill_refund_receiver_info(self, currency, receiver_info):
        """Fill receiver account information for the refund flow."""
        if self.is_foreign_currency(currency):
            return self.fill_foreign_refund_receiver_info(receiver_info)
        self.input_text(self.ACCOUNT_NAME, receiver_info['account_name'])
        self.input_text(self.ACCOUNT_NO, receiver_info['account_no'])
        sleep(1)
        self.choose_bank(receiver_info['bank_name'])
        self.click_element(self.DEPOSIT_BANK)
        sleep(1)
        self.input_text(self.DEPOSIT_BANK_INPUT, receiver_info['bank_branch_keyword'])
        sleep(1)
        self.page.keyboard.press('ArrowDown')
        sleep(1)
        self.page.keyboard.press('Enter')
        self.input_text(self.REMARK, receiver_info.get('remark', ''))
        return self

    def submit_transfer_bill(self):
        """Submit the transfer bill."""
        self.page.locator('//button[contains(., "\u63d0") and contains(., "\u4ea4")]').click()

    def handle_transfer_to_judicial(self, currency_amounts, receiver_info):
        """Run the full transfer-to-judicial flow."""
        self.log.info(f'开始移交司法机关流程，金额参数：{currency_amounts}')
        self.go_to_transfer_form()
        self.set_transfer_amounts(currency_amounts)
        self.fill_receiver_info(receiver_info)
        self.submit_transfer_bill()
        self.log.info('移交司法机关账单已提交')

    def handle_refund_single_currency(self, currency, amount, receiver_info, handle_fun=REFUND_FUN):
        """Run one refund submission. Each submission only handles one currency."""
        self.log.info(f'开始发还流程，币种：{currency}，金额参数：{amount}')
        self.go_to_refund_form(handle_fun)
        if not self.has_currency_row(currency):
            self.log.warning(f'当前页面不存在币种{currency}，跳过本次发还')
            return False
        self.select_currency_row(currency)
        self.set_transfer_amount(currency, amount)
        self.fill_refund_receiver_info(currency, receiver_info)
        self.submit_transfer_bill()
        self.log.info(f'发还账单已提交，币种：{currency}')
        return True

    def build_refund_currency_tasks(self, currency_amounts):
        """Split a multi-currency refund request into single-currency tasks."""
        return [(currency, amount) for currency, amount in currency_amounts.items()]
