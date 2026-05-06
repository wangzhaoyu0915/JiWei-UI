# data:2026/4/23
# file:test_10_forfeit_casebill
# Author:Codex
from pytest_assume.plugin import assume

from common.comm_driver import page
from pageObjects.mainpage import MainPage
from pageObjects.capitalManage.forfeitcasebillpage import ForfeitCasebillPage


def test_forfeit_casebill():
    MainPage().open_casemanagepage()
    page.wait_for_timeout(1000)
    page.locator('.ant-table-tbody>tr:nth-child(1)>td:nth-child(1) a:nth-child(1)').click()
    page.wait_for_timeout(1500)
    page.locator('//button[contains(., "\u6d89\u6848\u6b3e\u5904\u7f6e")]').click()
    page.wait_for_url('**/funds-manage/increased-case-bill/**', timeout=10000)

    forfeit_page = ForfeitCasebillPage()
    forfeit_page.handle_forfeit_casebill({'RMB': 'part'})
    page.wait_for_timeout(3000)

    with assume:
        assert page.get_by_text('\u8d26\u5355\u63d0\u4ea4\u6210\u529f').is_visible()
