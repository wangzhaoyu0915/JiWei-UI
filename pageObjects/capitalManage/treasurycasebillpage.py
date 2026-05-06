# data:2026/4/24
# file:treasurycasebillpage
# Author:Codex
from decimal import Decimal, ROUND_HALF_UP
import re
import random
import string

from pageObjects.capitalManage.transfercasebillpage import TransferCasebillPage


class TreasuryCasebillPage(TransferCasebillPage):
    HANDLE_TYPE = '涉案金上缴国库'
    HANDLE_FUN = '纪监察罚没收入'
    TURNOVER_TYPE = '纪检监察罚没收入-职务犯罪所得'
    TREASURY_HANDLE_TYPE = '//*[@title="处置类型"]/parent::div/following-sibling::div[1]'
    TREASURY_HANDLE_FUN = '//*[@title="处置方式"]/parent::div/following-sibling::div[1]'
    TREASURY_TURNOVER_TYPE = '//*[@title="上缴类型"]/parent::div/following-sibling::div[1]'
    TREASURY_VISIBLE_OPTION = (
        '//div[contains(@class,"ant-select-dropdown") and '
        'not(contains(@class,"ant-select-dropdown-hidden"))]//li[normalize-space(text())="{}"]'
    )
    TREASURY_CODE_INPUT = '//*[@title="非税缴款码"]/parent::div/following-sibling::div[1]//input'
    TREASURY_RESET_BUTTON = (
        "xpath=//*[contains(@class,'code-input-group')]//*[self::button or @role='button']"
        "[contains(., '重') and contains(., '置')]"
    )
    TREASURY_REFRESH_BUTTON = (
        "xpath=(//div[contains(@class,'validating')]//*[self::button or @role='button']"
        "[contains(., '刷新') and contains(., '结果') and (contains(., '校验') or contains(., '验证'))])[1]"
    )
    TREASURY_NEXT_BUTTON = '//*[text()="下一步"]'
    TREASURY_SUBMIT_BUTTON = '//button[contains(., "提") and contains(., "交")]'
    TREASURY_VALIDATION_AREA = (
        'xpath=(//div[contains(@class,"validating") or contains(@class,"validation") '
        'or contains(@class,"code-input-group")]/ancestor::*[contains(@class,"ant-form-item")][1])[1]'
    )

    def select_visible_option(self, option_text):
        """Select one option from the currently visible AntD dropdown."""
        self.click_element(self.TREASURY_VISIBLE_OPTION.format(option_text))

    def fill_step_one_base(self, handle_fun=HANDLE_FUN, turnover_type=TURNOVER_TYPE):
        """Fill required step-one selects for treasury disposal."""
        self.log.info(f'填写上缴国库第一步，处置方式：{handle_fun}，上缴类型：{turnover_type}')
        self.click_element(self.TREASURY_HANDLE_TYPE)
        self.select_visible_option(self.HANDLE_TYPE)
        self.page.wait_for_timeout(400)

        self.click_element(self.TREASURY_HANDLE_FUN)
        self.select_visible_option(handle_fun)
        self.page.wait_for_timeout(400)

        self.click_element(self.TREASURY_TURNOVER_TYPE)
        self.select_visible_option(turnover_type)
        self.page.wait_for_timeout(400)

    def fill_nontax_code(self, nontax_code):
        """Fill non-tax payment code for pre-mode treasury flow."""
        self.log.info(f'填写非税缴款码：{nontax_code}')
        self.input_text(self.TREASURY_CODE_INPUT, nontax_code)

    def _click_verify_button(self):
        """Click verify/check button in non-tax code area."""
        self.page.keyboard.press('Tab')
        self.page.wait_for_timeout(500)

        verify_locators = [
            '//button[(contains(., "验") and contains(., "证")) and not(contains(., "刷新"))]',
            '//button[(contains(., "校") and contains(., "验")) and not(contains(., "刷新"))]',
            '//*[@role="button" and ((contains(., "验") and contains(., "证")) '
            'or (contains(., "校") and contains(., "验"))) and not(contains(., "刷新"))]',
            '//*[contains(@class, "ant-btn") and ((contains(., "验") and contains(., "证")) '
            'or (contains(., "校") and contains(., "验"))) and not(contains(., "刷新"))]',
        ]

        code_row = self.page.locator(
            '//*[contains(@title, "非税缴款码")]/ancestor::*[contains(@class,"ant-form-item")]'
        )
        if code_row.count() > 0:
            row_verify = code_row.first.locator(
                'xpath=.//*[contains(@class, "ant-btn") and '
                '((contains(., "验") and contains(., "证")) or (contains(., "校") and contains(., "验")))]'
            )
            if row_verify.count() > 0 and row_verify.first.is_visible():
                row_verify.first.click(force=True)
                self.log.info('已点击非税缴款码校验按钮')
                return True

        for xpath in verify_locators:
            current = self.page.locator(xpath)
            if current.count() > 0 and current.first.is_visible():
                current.first.click(force=True)
                self.log.info('已点击非税缴款码校验按钮')
                return True
        self.log.error('未找到可点击的非税缴款码校验按钮')
        return False

    def _get_validation_result_text(self):
        """Read validation result text with priority on non-tax validation area."""
        area = self.page.locator(self.TREASURY_VALIDATION_AREA)
        if area.count() > 0 and area.first.is_visible():
            return area.first.inner_text()
        return self.page.locator('body').inner_text()

    def _parse_nontax_total_amount(self, text):
        """Parse payment total amount from validation result text."""
        pattern = r'缴(?:费|款)总金额(?:（非税）)?\s*[￥¥]?\s*([0-9,]+(?:\.[0-9]+)?)'
        matched = re.search(pattern, text)
        if not matched:
            return None
        amount = Decimal(matched.group(1).replace(',', '')).quantize(Decimal('0.00'), rounding=ROUND_HALF_UP)
        return f'{amount}'

    def _get_current_validation_amount(self):
        """Return validation total amount only when current validation result is successful."""
        result_text = self._get_validation_result_text()
        body_text = self.page.locator('body').inner_text()
        normalized_text = body_text.replace(' ', '').replace('\u3000', '').replace('\n', '')
        success = (
            ('校验通过' in normalized_text) or
            ('验证通过' in normalized_text) or
            ('缴款总金额' in normalized_text) or
            ('缴费总金额' in normalized_text)
        )
        if not success:
            return None
        amount = self._parse_nontax_total_amount(result_text)
        if amount:
            return amount
        return self._parse_nontax_total_amount(body_text)

    def _refresh_validation_result_once(self):
        """Wait 5 seconds, click refresh result once, then read validation result."""
        self.page.wait_for_timeout(5000)
        refresh_locator = self.page.locator(self['treasury_code_check_result'])
        if refresh_locator.count() == 0 or not refresh_locator.first.is_visible():
            self.log.warning('未找到可见的刷新校验结果按钮，直接检查页面校验结果')
            return self._get_current_validation_amount()
        refresh_locator.first.click(force=True)
        self.log.info('已点击刷新校验结果按钮')
        self.page.wait_for_timeout(1500)
        checked_total = self._get_current_validation_amount()
        self.log.info(f'非税缴款码刷新后缴款总金额：{checked_total}')
        return checked_total

    def _reset_nontax_code(self):
        """Click reset button in non-tax code area."""
        reset_locator = self.page.locator(self.TREASURY_RESET_BUTTON)
        if reset_locator.count() > 0 and reset_locator.first.is_visible():
            reset_locator.first.click(force=True)
            self.log.warning('非税缴款码校验未成功，已点击重置按钮')
            self.page.wait_for_timeout(500)
            return True
        self.log.error('非税缴款码校验未成功，但未找到可点击的重置按钮')
        return False

    def check_nontax_code(self, nontax_code, timeout_ms=30000):
        """
        Validate non-tax code until success or total timeout.
        Each round: verify -> wait 5s -> refresh result; if not passed, reset and retry.
        """
        deadline = self.page.evaluate('Date.now()') + timeout_ms
        retry_index = 0
        while self.page.evaluate('Date.now()') < deadline:
            self.log.info(f'开始第{retry_index + 1}轮非税缴款码校验')
            if self._click_verify_button():
                checked_total = self._refresh_validation_result_once()
                if checked_total:
                    self.log.info(f'第{retry_index + 1}轮非税缴款码校验成功，缴款总金额：{checked_total}')
                    return checked_total

            if self.page.evaluate('Date.now()') >= deadline:
                break
            if not self._reset_nontax_code():
                return False
            retry_index += 1
            self.fill_nontax_code(self.build_retry_nontax_code(nontax_code, retry_index))
            self.page.wait_for_timeout(500)
        self.log.error(f'非税缴款码校验超时，最大等待毫秒：{timeout_ms}')
        return None

    def build_retry_nontax_code(self, nontax_code, retry_index):
        """Build a new non-tax code for each retry to avoid repeated validation payloads."""
        suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        return f'{nontax_code}{retry_index}{suffix}'

    def get_nontax_total_amount(self, timeout_ms=20000):
        """Read and parse non-tax total amount shown after successful check."""
        deadline = self.page.evaluate('Date.now()') + timeout_ms
        while self.page.evaluate('Date.now()') < deadline:
            amount = self._get_current_validation_amount()
            if amount:
                return amount
            self.page.wait_for_timeout(500)
        raise ValueError('未能获取“缴费/缴款总金额（非税）”')

    def go_next_step(self):
        """Go from step one to step two."""
        self.click_element(self.TREASURY_NEXT_BUTTON)
        self.page.wait_for_timeout(1200)

    def submit_treasury_bill(self):
        """Submit treasury bill on step two."""
        self.click_element(self.TREASURY_SUBMIT_BUTTON)

    def fill_step_two_amounts(self, currency_amounts, verified_total=None):
        """
        Fill step-two amounts.
        - pre mode: force the first currency amount to verified total
        - post mode: resolve full/part/numeric amount from caller params
        """
        if verified_total is not None:
            target_currency = next(iter(currency_amounts.keys()), 'RMB')
            self.set_transfer_amount(target_currency, verified_total)
            return
        self.set_transfer_amounts(currency_amounts)

    def handle_treasury_pre_mode(
        self,
        currency_amounts,
        nontax_code,
        verify_code=False,
        handle_fun=HANDLE_FUN,
        turnover_type=TURNOVER_TYPE,
        check_timeout_ms=30000
    ):
        """Run treasury flow in non-tax pre mode."""
        if not verify_code:
            raise ValueError('非税缴款码（前置）模式必须先校验，未校验不允许下一步')

        self.log.info(f'开始上缴国库前置流程，金额参数：{currency_amounts}')
        self.fill_step_one_base(handle_fun, turnover_type)
        self.fill_nontax_code(nontax_code)

        verified_total = None
        checked_total = self.check_nontax_code(nontax_code, timeout_ms=check_timeout_ms)
        if not checked_total:
            self.log.error('上缴国库前置流程失败：非税缴款码未校验成功')
            return False

        verified_total = checked_total
        self.log.info(f'前置模式按本轮非税校验缴款总金额填写：{verified_total}')

        self.go_next_step()
        self.fill_step_two_amounts(currency_amounts, verified_total)
        self.submit_treasury_bill()
        self.log.info('上缴国库前置账单已提交')
        return True

    def handle_treasury_post_mode(
        self,
        currency_amounts,
        handle_fun=HANDLE_FUN,
        turnover_type=TURNOVER_TYPE
    ):
        """Run treasury flow in non-tax bank account post mode."""
        self.log.info(f'开始上缴国库后置流程，金额参数：{currency_amounts}')
        self.fill_step_one_base(handle_fun, turnover_type)
        self.go_next_step()
        self.fill_step_two_amounts(currency_amounts)
        self.submit_treasury_bill()
        self.log.info('上缴国库后置账单已提交')
        return True
