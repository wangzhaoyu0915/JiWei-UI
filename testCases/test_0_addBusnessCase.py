# data:2026/3/24
# file:test_addBusnessCase
# Author:Stella
from pageObjects.mainpage import MainPage
from utils.handle_path import CasePath
from utils.tools import get_yaml_data
import pytest
from time import sleep

business_list = get_yaml_data(CasePath.datapath / 'business_list.yaml')
@pytest.mark.parametrize('business_name,business_type,basic_type', business_list)

def test_addBusnessCase(business_name,business_type,basic_type):
    mainpage = MainPage()
    mainpage.open_businesspage().open_businessconfigpage().add_business(business_name,business_type,basic_type)
    sleep(3)
    mainpage.open_mainpage()

