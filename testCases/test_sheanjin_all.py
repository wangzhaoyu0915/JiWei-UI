# data:2026/4/2
# file:test_sheanjinjin_alltest
# Author:Stella
from time import sleep

from pytest_assume.plugin import assume
from API.pay import pay
from pageObjects.caseManage.caseListPage import CaseListPage
from pageObjects.mainpage import MainPage
from testCases.test_2_addcase import add_case_action
from utils.handle_path import CasePath

from utils.tools import  update_gaozhishu_yaml, get_yaml_data, fill_case_list_yaml
import pytest

handle_list=get_yaml_data(CasePath.datapath / 'casebillhandle_list.yaml')
@pytest.mark.parametrize('business_type',handle_list)
def test_sheanjin_all(business_type):
    # 新增账单
    fill_case_list_yaml()
    case_list = get_yaml_data(CasePath.datapath / 'case_list.yaml')
    caseno, case_detail= case_list[0]
    add_case_action(caseno, case_detail)
    sleep(5)
    caseListpage = CaseListPage()
    with assume:
        assert caseListpage.get_first_case_number() == caseno

    # 涉案金缴款
    sheanjin = MainPage().open_sheanjinpage()
    sheanjin.refresh_page()
    gaozhishu = sheanjin.get_first_notice().get_gaozhishu_text()
    update_gaozhishu_yaml(*gaozhishu)
    gaozhishu_list = get_yaml_data(CasePath.datapath / 'gaozhishu.yaml')
    pay_result = pay(gaozhishu_list)
    amount = gaozhishu_list['amount']
    with assume:
        assert pay_result == 200

    # 拉取流水
    MainPage().open_bankstatementpage().get_bank_statement_fun()

    # 处置账单:进案件详情，进处置页面，调用处置方法
    handle_page = MainPage().open_casemanagepage().open_first_case_detail().open_casebillhandlepage() # 打开处置页面
    handle_page.casebill_handle(business_type, amount)
    sheanjin_page = MainPage().open_sheanjinpage()
    sheanjin_page.refresh_page()
    with assume:
        assert amount in sheanjin_page.get_first_amount()
    # sheanjin_page.handle_turnover_bill()
