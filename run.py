# data:2026/3/23
# file:run.py
# Author:Stella
import pytest
from utils.handle_path import CasePath

test_files = [
    str(CasePath.casepath / 'test_1_login.py'),
    # str(CasePath.casepath / 'test_0_addBusnessCase.py'), # 新增基础业务类型配置，创建租户后执行一次
    str(CasePath.casepath / 'test_2_addcase.py'),  # 新增案件
    # str(CasePath.casepath / 'test_6_sheanjin_pay.py'), # 测试涉案金账单支付(人民币)
    # str(CasePath.casepath / 'test_7_multi_pay.py'),# 多币种批量支付
    # str(CasePath.casepath / 'test_8_transfer_to_judicial.py'), # 移交
    # str(CasePath.casepath / 'test_9_refund_casebill.py'),# 发还

    # str(CasePath.casepath / 'test_10_forfeit_casebill.py'),# 罚没下账

    # str(CasePath.casepath / 'test_11_treasury_casebill.py'), # 上缴国库
    # str(CasePath.casepath / 'test_handle_single.py'),
    # str(CasePath.casepath / 'test_sheanjin_all.py'),
]

if __name__ == '__main__':
    allure_results = CasePath.rootpath / 'output' / 'allure-results'
    pytest.main([
        '-s',
        *test_files,
        f'--alluredir={allure_results}',
        '--clean-alluredir',
    ])
