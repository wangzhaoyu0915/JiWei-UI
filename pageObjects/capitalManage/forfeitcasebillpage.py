# data:2026/4/23
# file:forfeitcasebillpage
# Author:Codex
from pageObjects.capitalManage.transfercasebillpage import TransferCasebillPage


class ForfeitCasebillPage(TransferCasebillPage):
    FORFEIT_TYPE = '\u7f5a\u6ca1\u4e0b\u8d26'
    FORFEIT_FUN = '\u7eaa\u76d1\u5bdf\u7f5a\u6ca1\u6536\u5165'
    FINE_TYPE = '\u7eaa\u68c0\u76d1\u5bdf\u7f5a\u6ca1\u6536\u5165-\u804c\u52a1\u72af\u7f6a\u6240\u5f97'
    FORFEIT_HANDLE_TYPE = '//*[@title="\u5904\u7f6e\u7c7b\u578b"]/parent::div/following-sibling::div[1]'
    FORFEIT_HANDLE_FUN = '//*[@title="\u5904\u7f6e\u65b9\u5f0f"]/parent::div/following-sibling::div[1]'
    FORFEIT_FINE_TYPE = '//*[contains(text(),"\u7f5a\u6ca1\u7c7b\u578b")]/parent::div/following-sibling::div[1]'
    FORFEIT_SELECT_OPTION = '//li[normalize-space(text())="{}"]'
    FORFEIT_NEXT_BUTTON = '//*[text()="\u4e0b\u4e00\u6b65"]'
    FORFEIT_SUBMIT_BUTTON = '//button[contains(., "\u63d0") and contains(., "\u4ea4")]'

    def wait_step_one_ready(self):
        """Wait until the forfeit step-one form can be operated."""
        self.log.info('等待罚没下账第一步表单可操作')
        self.get_element(self.FORFEIT_HANDLE_TYPE).wait_for(state='visible')

    def wait_step_two_ready(self):
        """Wait until the forfeit amount table is visible."""
        self.log.info('等待罚没下账第二步金额表格显示')
        self.page.get_by_text('\u672c\u6b21\u7f5a\u6ca1\u4e0b\u8d26\u91d1\u989d').wait_for(state='visible')

    def select_handle_type(self, handle_type=FORFEIT_TYPE):
        """Select the disposal type as forfeit posting."""
        self.log.info(f'选择罚没下账处置类型：{handle_type}')
        self.click_element(self.FORFEIT_HANDLE_TYPE)
        self.click_element(self.FORFEIT_SELECT_OPTION.format(handle_type))

    def select_handle_fun(self, handle_fun=FORFEIT_FUN):
        """Select the forfeit income mode."""
        self.log.info(f'选择罚没下账处置方式：{handle_fun}')
        self.click_element(self.FORFEIT_HANDLE_FUN)
        self.click_element(self.FORFEIT_SELECT_OPTION.format(handle_fun))

    def select_fine_type(self, fine_type=FINE_TYPE):
        """Select the fine category required on step one."""
        self.log.info(f'选择罚没类型：{fine_type}')
        self.click_element(self.FORFEIT_FINE_TYPE)
        self.click_element(self.FORFEIT_SELECT_OPTION.format(fine_type))

    def go_to_forfeit_form(self, handle_fun=FORFEIT_FUN, fine_type=FINE_TYPE):
        """Complete step one and enter the forfeit amount form."""
        self.log.info('开始进入罚没下账第二步表单')
        self.wait_step_one_ready()
        self.select_handle_type(self.FORFEIT_TYPE)
        self.page.wait_for_timeout(500)
        self.select_handle_fun(handle_fun)
        self.page.wait_for_timeout(500)
        self.select_fine_type(fine_type)
        self.page.wait_for_timeout(800)
        self.click_element(self.FORFEIT_NEXT_BUTTON)
        self.wait_step_two_ready()
        self.log.info('已进入罚没下账第二步表单')
        return self

    def submit_forfeit_bill(self):
        """Submit the forfeit bill."""
        self.log.info('提交罚没下账账单')
        self.click_element(self.FORFEIT_SUBMIT_BUTTON)

    def handle_forfeit_casebill(self, currency_amounts, handle_fun=FORFEIT_FUN, fine_type=FINE_TYPE):
        """Run the full forfeit flow and fill amounts by currency."""
        self.log.info(f'开始罚没下账流程，金额参数：{currency_amounts}')
        self.go_to_forfeit_form(handle_fun, fine_type)
        self.page.wait_for_timeout(500)
        self.set_transfer_amounts(currency_amounts)
        self.page.wait_for_timeout(800)
        self.submit_forfeit_bill()
        self.log.info('罚没下账账单已提交')
