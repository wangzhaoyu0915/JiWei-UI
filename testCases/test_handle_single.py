# data:2026/4/15
# file:test_handle_single
# Author:Stella
from pytest_assume.plugin import assume

from pageObjects.mainpage import MainPage


def test_bill_handle():
    handle_page = MainPage().open_casemanagepage().open_first_case_detail().open_casebillhandlepage()
    handle_page.casebill_handle('移交', '1')
    sheanjin_page = MainPage().open_sheanjinpage()
    sheanjin_page.refresh_page()
    with assume:
        assert '1' in sheanjin_page.get_first_amount()
