# data:2026/3/27
# file:test_pay
# Author:Stella
from time import sleep

from pytest_assume.plugin import assume
from API.pay import pay
from pageObjects.bankstatementpage import BankStatementPage
from pageObjects.mainpage import MainPage
from utils.handle_path import CasePath
from utils.tools import update_gaozhishu_yaml, get_yaml_data


def test_pay():
    sheanjin = MainPage().open_sheanjinpage()
    sheanjin.refresh_page()
    gaozhishu = sheanjin.get_first_notice().get_gaozhishu_text()
    update_gaozhishu_yaml(*gaozhishu)
    gaozhishu_list = get_yaml_data(CasePath.datapath / 'gaozhishu.yaml')
    pay_result = pay(gaozhishu_list)
    with assume:
        assert pay_result == 200
        sleep(3)
    MainPage().open_bankstatementpage().get_bank_statement_fun()