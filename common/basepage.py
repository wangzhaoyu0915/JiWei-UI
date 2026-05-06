from common.comm_driver import page
from utils.handle_loguru import log
from utils.handle_path import CasePath
from utils.tools import get_yaml_data


class BasePage:
    def __init__(self):
        self.page = page
        self.log = log
        '''这样只能访问当前类的定位器，无法访问父类的定位器'''
        # 所有页面的locator
        # self.locators = get_yaml_data(CasePath.configpath / 'allelements.yaml')[self.__class__.__name__] # 获取当前类名

        '''改成可以访问父类的定位器'''
        # 先定义一个定位器，包含当前类和所有父类的定位器
        all_locators = {}
        yaml_data = get_yaml_data(CasePath.configpath / 'allelements.yaml')

        # 遍历继承链，获取所有父类的定位器
        for cls in self.__class__.__mro__:
            # 跳过 object 基类
            if cls.__name__ == 'object':
                continue
            if cls.__name__ in yaml_data:
                all_locators.update(yaml_data[cls.__name__])
        self.locators = all_locators
        # 把locator拆分成name和locator
        for element_name,locator in self.locators.items():
            setattr(self,element_name,locator)  # 把locator属性添加到当前类中

    def open_url(self,url):
        log.info(f'打开url地址:{url}')
        self.page.goto(url)

    def get_element(self, locator):
        return self.page.locator(locator)

    def click_element(self,locator):
        self.get_element(locator).click()

    def input_text(self,locator,text):
        # self.get_element(locator).fill(text)
        element = self.get_element(locator)
        element.wait_for(state='visible')  # 添加显示等待
        element.fill(text)

    def get_text(self,locator):
        return self.get_element(locator).text_content()

    # 封装获取属性值的方法 重写魔术方法__getitem__
    def __getitem__(self, item):
        return self.locators[item]

    def get_page_title(self):
        """获取当前页面标题"""
        return self.page.title()


