# data:2026/3/24
# file:addBusinessPage
# Author:Stella
from common.basepage import BasePage

class AddBusinessPage(BasePage):

    def add_business(self,business_name,business_type,basic_type):
        self.log.info(f'开始新增业务类型配置，名称：{business_name}，资金类型：{business_type}，基础业务：{basic_type}')
        if basic_type != '上缴国库':
            # 业务类型名称
            self.input_text(self['business_name'], business_name)
            self.click_element(self['enable'])
            self.click_element(self['enable_idx'])
            #  选择业务资金类型
            # self.click_element(self['business_type_idx'].format(business_type))
            self.click_element(self['business_type'])
            self.click_element(self['business_type_idx'].format(business_type))
            # 选择基础业务
            self.click_element(self['basic_type'])
            if basic_type == '扣押':
                self.page.keyboard.press('Enter')
            elif basic_type == '发还':
                self.page.keyboard.press('ArrowDown')
                self.page.keyboard.press('Enter')
            elif basic_type == '移交':
                self.page.keyboard.press('ArrowDown')
                self.page.keyboard.press('ArrowDown')
                self.page.keyboard.press('ArrowDown')
                self.page.keyboard.press('Enter')
            # elif basic_type == '罚没下账':
            #     self.page.keyboard.press('ArrowDown')
            #     self.page.keyboard.press('ArrowDown')
            #     self.page.keyboard.press('ArrowDown')
            #     self.page.keyboard.press('ArrowDown')
            #     self.page.keyboard.press('Enter')

            if basic_type == '扣押':
                # 选择办案民警可操作入账
                self.click_element(self['police_allow'])
                self.click_element(self['police_allow_idx'])
                # 选择角色
                self.click_element(self['select_role1'])
                self.page.keyboard.press('Enter')
            elif basic_type == '移交' or '发还':
                # 手动打款
                self.click_element(self['manual_operation'])
                self.page.keyboard.press('ArrowDown')
                self.page.keyboard.press('Enter')



            # 选择是否展示银行回执
            self.click_element(self['bank_huizhi'])
            self.page.keyboard.press('Enter')
            # 选择是否展示银行回单
            self.click_element(self['bank_huidan'])
            self.page.keyboard.press('Enter')

            self.click_element(self['confirm'])
            self.log.info(f'业务类型配置已提交，名称：{business_name}')
        else:
            # 上缴国库
            self.input_text(self['business_name'], business_name)
            self.click_element(self['enable'])
            self.click_element(self['enable_idx'])
            #  选择业务资金类型
            # self.click_element(self['business_type_idx'].format(business_type))
            self.click_element(self['business_type'])
            self.click_element(self['business_type_idx'].format(business_type))
            # 选择基础业务--上缴国库
            self.click_element(self['basic_type'])
            self.page.keyboard.press('ArrowDown')
            self.page.keyboard.press('ArrowDown')
            self.page.keyboard.press('Enter')

            # 选择上缴模式
            self.click_element(self['handover_mode'])
            self.page.keyboard.press('ArrowDown')
            self.page.keyboard.press('Enter')

            self.click_element(self['manual_operation'])
            self.page.keyboard.press('ArrowDown')
            self.page.keyboard.press('Enter')

            # 选择角色
            self.click_element(self['select_role1'])
            self.page.keyboard.press('Enter')
            self.click_element(self['remark'])

            # 选择是否展示银行回执
            self.click_element(self['bank_huizhi'])
            self.page.keyboard.press('Enter')
            # 选择是否展示银行回单
            self.click_element(self['bank_huidan'])
            self.page.keyboard.press('Enter')

            self.click_element(self['confirm'])
            self.log.info(f'上缴国库业务类型配置已提交，名称：{business_name}')
