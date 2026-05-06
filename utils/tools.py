import datetime
import yaml,re

from utils.certificate_id import IDCardGenerator
from utils.handle_path import CasePath
from utils.random4num import Random4Num


def get_yaml_data(yaml_file):
    try:
        with open(yaml_file, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except UnicodeDecodeError:
        pass

    try:
        with open(yaml_file, 'r', encoding='utf-8', errors='ignore') as f:
            return yaml.safe_load(f)
    except UnicodeDecodeError:
        pass

    with open(yaml_file, 'r', encoding='gbk') as f:
        return yaml.safe_load(f)


# ... existing code ...

def fill_case_list_yaml():
    """
    生成测试数据并填充到 case_list.yaml 文件
    第一步：打开文件
    第二步：覆盖写入列表形式的数据
    """
    import yaml
    # 生成列表元素数据
    case_number = 'Test' + get_current_date() + Random4Num().retrunum()
    # 构建数据列表（与 YAML 格式一致：外层列表包含一个子列表）
    data_list = [
        [
            case_number,  # caseno - 案件代号
            '案件详情',  # case_detail - 案件详情
        ]
    ]

    yaml_file = CasePath.datapath / 'case_list.yaml'

    # 第一步：打开文件（覆盖模式 'w'）
    with open(yaml_file, 'w', encoding='utf-8') as f:
        # 第二步：覆盖写入列表数据（使用默认流格式，保持单行）
        yaml.dump(data_list, f, allow_unicode=True, default_flow_style=None)
    return data_list[0]  # 返回内层列表供测试使用


# ... existing code ...


def get_current_date():
    """
    获取当前 8 位日期，格式：YYYYMMDD
    """
    return datetime.datetime.now().strftime('%Y%m%d')

def update_gaozhishu_yaml(receive_account,receive_account_no,amount):
    if isinstance(amount, str):
        amount = amount.strip()
        amount = re.sub(r'[^\d.]', '', amount)  # 只保留数字和点,去除所有非数字和小数点的字符
    gaozhishu_data = {
        "accountName": receive_account,
        "accountNo": receive_account_no,
        "amount": amount,
        "remark": '',
        "payAccountName": "付款户名",
        "payAccountNo": "6217000000030124"
    }
    yaml_file = CasePath.datapath / 'gaozhishu.yaml'
    with open(yaml_file, 'w', encoding='utf-8') as f:
        yaml.dump(gaozhishu_data, f, allow_unicode=True, default_flow_style=None)
    return gaozhishu_data


def update_gaozhishu_list_yaml(pay_items):
    gaozhishu_list = []
    for item in pay_items:
        account_name = str(item.get('accountName', '')).strip()
        account_no = str(item.get('accountNo', '')).strip()
        amount = item.get('amount', '')
        currency = str(item.get('currency', '')).strip()
        remark = str(item.get('remark', '')).strip()

        if not account_no:
            continue

        if isinstance(amount, str):
            amount = amount.strip()
            amount = re.sub(r'[^\d.]', '', amount)

        gaozhishu_list.append({
            "currency": currency,
            "accountName": account_name,
            "accountNo": account_no,
            "amount": amount,
            "remark": remark,
            "payAccountName": "付款户名",
            "payAccountNo": "6217000000030124"
        })

    yaml_file = CasePath.datapath / 'gaozhishu.yaml'
    with open(yaml_file, 'w', encoding='utf-8') as f:
        yaml.dump(gaozhishu_list, f, allow_unicode=True, default_flow_style=None)
    return gaozhishu_list


if __name__ == '__main__':
    # 这样写文件的绝对路径不灵活，
    # print(get_yaml_data(r'D:\AutoTest\Autotest-2505\涉案财物\testdatas\login.yaml'))
    # 可以写一个工具，获取项目路径，然后拼接路径
    # print()
    fill_case_list_yaml()
