# data:2026/4/24
# file:test_11_treasury_casebill
# Author:Codex
from pytest_assume.plugin import assume

from common.comm_driver import page
from pageObjects.mainpage import MainPage
from pageObjects.capitalManage.treasurycasebillpage import TreasuryCasebillPage


def test_treasury_casebill():
    business_page = MainPage().open_businesspage()
    handover_mode = business_page.get_treasury_handover_mode()

    MainPage().open_casemanagepage()
    page.wait_for_timeout(1000)
    page.locator('.ant-table-tbody>tr:nth-child(1)>td:nth-child(1) a:nth-child(1)').click()
    page.wait_for_timeout(1500)
    page.locator('//button[contains(., "\u6d89\u6848\u6b3e\u5904\u7f6e")]').click()
    page.wait_for_timeout(1200)

    if '\u540e\u7f6e' in handover_mode:
        submitted = TreasuryCasebillPage().handle_treasury_post_mode({'RMB': 'part'})
        with assume:
            assert submitted is True
        page.wait_for_timeout(3000)
        with assume:
            assert page.get_by_text('\u8d26\u5355\u63d0\u4ea4\u6210\u529f').is_visible()
    else:
        submitted = TreasuryCasebillPage().handle_treasury_pre_mode(
            {'RMB': 'part'},
            'NSJKMTEST001',
            verify_code=True,
            check_timeout_ms=210000
        )
        with assume:
            assert submitted is True
        page.wait_for_timeout(3000)
        with assume:
            assert page.get_by_text('\u8d26\u5355\u63d0\u4ea4\u6210\u529f').is_visible()
