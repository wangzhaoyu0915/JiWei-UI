import pytest

from configs.configs import Configs
from pageObjects.loginpage import LoginPage
from utils.handle_path import CasePath
from utils.tools import get_yaml_data

user_list=get_yaml_data(CasePath.datapath / 'login.yaml')
@pytest.mark.parametrize('hostname,username,password,msg_locator,msg',user_list)
def test_login_fail(hostname,username,password,msg_locator,msg):
    login_page = LoginPage()
    login_page.open_caseManagment_url()
    login_page.login_caseManagment_page(hostname,username,password)
    assert login_page.get_text(msg_locator)== msg

if __name__ == '__main__':
    pytest.main(['-s','test_1_login.py'])