from common.basepage import BasePage
from configs.configs import Configs
from pageObjects.mainpage import MainPage

'''
登录页面
1.打开登录url
2.输入用户名密码进行登录
'''

class LoginPage(BasePage):
    def open_caseManagment_url(self, url=Configs.HOST_7280):
        self.log.info(f'打开登录页：{url}')
        self.open_url(url)
        return self

    def login_caseManagment_page(self ,hostname,username,password):
        self.log.info(f'开始登录系统，租户：{hostname}，用户名：{username}')
        self.click_element(self['login_type_locator'])
        self.click_element(self['login_host_locator'])
        self.click_element(self['login_host_name_locator'].format(hostname))
        self.input_text(self['login_username_locator'],username)
        self.input_text(self['login_password_locator'],password)
        self.click_element(self['login_button_locator'])
        self.log.info(f'登录操作已提交，租户：{hostname}，用户名：{username}')
        return MainPage()
