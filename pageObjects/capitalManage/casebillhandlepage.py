# data:2026/3/31
# file:baozhengjinhandlepage
# Author:Stella
import pyautogui
import pyperclip
from time import sleep

from common.basepage import BasePage


class CasebillHandlePage(BasePage):
    def casebill_handle(self,business_type,amount):  # 移交
        self.log.info(f'开始旧版处置流程，业务类型：{business_type}，金额：{amount}')

        if business_type == '发还':
            self.log.info('选择处置类型：发还')
            self.click_element(self['handle_type'])
            self.page.keyboard.press('ArrowDown')
            self.page.keyboard.press('Enter')
            sleep(1)
        elif business_type == '上缴国库':
            self.log.info('选择处置类型：上缴国库')
            self.click_element(self['handle_type'])
            self.page.keyboard.press('ArrowDown')
            self.page.keyboard.press('ArrowDown')
            self.page.keyboard.press('Enter')
            sleep(1)
        elif business_type == '移交':
            self.log.info('选择处置类型：移交')
            self.click_element(self['handle_type'])
            self.page.keyboard.press('Enter')
            sleep(1)
        # 处置资金第一步，三种方式都一样
        sleep(1)
        self.click_element(self['handle_fun'])
        self.page.keyboard.press('Enter')
        sleep(1)
        if business_type == '上缴国库':
            self.log.info('选择上缴类型')
            self.click_element(self['turnover_type'])
            self.page.keyboard.press('Enter')
        self.click_element(self['next_button1'])

        # 第二步，根据业务类型做不同操作
        self.log.info(f'填写旧版处置金额：{amount}')
        self.click_element(self['amount'])
        self.input_text(self['amount_text'],amount)
        self.click_element(self['amount_ok'])
        if business_type == '发还' or business_type == '移交':
            if business_type == '移交':
                self.log.info('填写移交接收单位信息')
                self.input_text(self['receive_unit'],"单位")
                self.click_element(self['receive_unit_type'])
                self.page.keyboard.press('Enter')
            self.input_text(self['account_name'],'张果果')
            self.input_text(self['account_no'],'6217000010008594890')
            self.click_element(self['depsit_bank']) # 先定位到下拉表，点击开
            sleep(1)
            self.input_text(self['depsit_bank_input'],'架松')
            sleep(1)
            self.page.keyboard.press('ArrowDown') # 向下箭头
            sleep(1)
            self.page.keyboard.press('Enter')
            sleep(1)
            self.input_text(self['remark'],'自动化添加备注')
            self.click_element(self['submit_button'])
            self.log.info(f'{business_type}处置账单已提交')
        else:
            self.click_element(self['submit_button'])
            self.log.info(f'{business_type}处置账单已提交')



