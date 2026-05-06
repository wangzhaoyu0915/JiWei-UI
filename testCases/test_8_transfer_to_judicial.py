# data:2026/4/23
# file:test_8_transfer_to_judicial
# Author:Codex
from pytest_assume.plugin import assume

from common.comm_driver import page
from pageObjects.loginpage import LoginPage
from pageObjects.mainpage import MainPage
from pageObjects.capitalManage.transfercasebillpage import TransferCasebillPage
from utils.handle_path import CasePath
from utils.tools import get_yaml_data


def test_transfer_to_judicial():

    MainPage().open_casemanagepage()
    page.wait_for_timeout(1000)
    page.locator('.ant-table-tbody>tr:nth-child(1)>td:nth-child(1) a:nth-child(1)').click()
    page.wait_for_timeout(1500)
    page.locator('//button[contains(., "\u6d89\u6848\u6b3e\u5904\u7f6e")]').click()
    page.wait_for_timeout(1200)

    transfer_page = TransferCasebillPage()
    transfer_page.handle_transfer_to_judicial(
        {'RMB': 'part'},
        {
            'unit_name': '\u53f8\u6cd5\u673a\u5173\u6d4b\u8bd5\u5355\u4f4d',
            'unit_type': '\u6cd5\u9662',
            'contact_name': '\u5f20\u4e09',
            'contact_mobile': '13800138000',
            'account_name': '\u5f20\u679c\u679c',
            'account_no': '6217000010008594890',
            'bank_name': '\u67b6\u677e',
            'remark': '\u81ea\u52a8\u5316\u6dfb\u52a0\u5907\u6ce8',
        }
    )
    page.wait_for_timeout(3000)

    with assume:
        assert page.get_by_text('\u8d26\u5355\u63d0\u4ea4\u6210\u529f').is_visible()
