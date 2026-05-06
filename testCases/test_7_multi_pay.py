# data:2026/4/22
# file:test_7_multi_pay
# Author:Stella
from time import sleep

from pytest_assume.plugin import assume

from API.pay import pay
from pageObjects.mainpage import MainPage
from utils.handle_path import CasePath
from utils.tools import get_yaml_data, update_gaozhishu_list_yaml


def test_multi_pay():
    sheanjin = MainPage().open_sheanjinpage()
    sheanjin.refresh_page()
    gaozhishu_items = sheanjin.get_first_notice().get_gaozhishu_list()
    update_gaozhishu_list_yaml(gaozhishu_items)
    gaozhishu_list = get_yaml_data(CasePath.datapath / 'gaozhishu.yaml')
    currency_list = [pay_item['currency'] for pay_item in gaozhishu_list]

    for pay_item in gaozhishu_list:
        pay_result = pay(pay_item)
        with assume:
            assert pay_result == 200
            sleep(3)
    MainPage().open_bankstatementpage().get_bank_statement_list(currency_list)
