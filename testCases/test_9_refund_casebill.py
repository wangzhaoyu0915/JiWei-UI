# data:2026/4/23
# file:test_9_refund_casebill
# Author:Codex
from pytest_assume.plugin import assume

from common.comm_driver import page
from pageObjects.mainpage import MainPage
from pageObjects.capitalManage.transfercasebillpage import TransferCasebillPage


def test_refund_casebill():
    refund_tasks = {
        'RMB': 'part',
        'USD': 'part',
        'HKD': 'part',
    }
    receiver_info = {
        'account_name': '\u5f20\u679c\u679c',
        'account_no': '6217000010008594890',
        'bank_name': '\u67b6\u677e',
        'foreign_bank_name': '',
        'country_region': '\u4e2d\u56fd',
        'address': '\u4e0a\u6d77\u5e02\u6d66\u4e1c\u65b0\u533a\u81ea\u52a8\u5316\u6d4b\u8bd5\u5730\u5740',
        'bank_branch_keyword': '\u67b6\u677e',
        'remark': '\u81ea\u52a8\u5316\u53d1\u8fd8\u5907\u6ce8',
    }

    task_list = TransferCasebillPage().build_refund_currency_tasks(refund_tasks)
    for currency, amount in task_list:
        MainPage().open_casemanagepage()
        page.wait_for_timeout(1000)
        page.locator('.ant-table-tbody>tr:nth-child(1)>td:nth-child(1) a:nth-child(1)').click()
        page.wait_for_timeout(1500)
        page.locator('//button[contains(., "\u6d89\u6848\u6b3e\u5904\u7f6e")]').click()
        page.wait_for_timeout(1200)

        refund_page = TransferCasebillPage()
        submitted = refund_page.handle_refund_single_currency(currency, amount, receiver_info)
        if not submitted:
            continue
        page.wait_for_timeout(3000)

        with assume:
            assert page.get_by_text('\u8d26\u5355\u63d0\u4ea4\u6210\u529f').is_visible()
