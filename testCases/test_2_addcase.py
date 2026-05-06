# data:2026/3/20
# file:test_addcase
# Author:Stella
from pytest_assume.plugin import assume
from time import sleep
from pageObjects.caseManage.caseListPage import CaseListPage
from pageObjects.mainpage import MainPage
from utils.handle_path import CasePath
from utils.tools import get_yaml_data, fill_case_list_yaml
import pytest

fill_case_list_yaml()
case_list=get_yaml_data(CasePath.datapath / 'case_list.yaml')
# 新增案件的方法，方便其他用例中调用新增案件的用例
def add_case_action(caseno, case_detail):
    """新增案件的业务操作（可复用）"""
    add_case_page = MainPage().open_casemanagepage().add_casepage()
    add_case_page.add_case(caseno, case_detail)



@pytest.mark.parametrize('caseno,case_detail',case_list)
def test_add_case(caseno,case_detail):
    add_case_action(caseno, case_detail)
    sleep(5)
    caseListpage = CaseListPage()
    with assume:
        assert caseListpage.get_first_case_number() == caseno

if __name__ == '__main__':
    pytest.main(['-s', 'testCases/test_1_login.py','test_2_addcase.py'])
