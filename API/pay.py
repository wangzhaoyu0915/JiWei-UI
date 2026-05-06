import requests

from configs.configs import Configs
from utils.handle_path import CasePath
from utils.tools import get_yaml_data


def pay(in_data):
    url = f'{Configs.CASE_PAY_HOST}{Configs.PAY_API}'
    headers = {
        'Content-Type':'application/json',
        'Accept':'application/json'
    }
    res = requests.post(url,json=in_data,headers=headers)
    return res.status_code  # res.json(),

if __name__ == '__main__':
    in_data = get_yaml_data(CasePath.datapath / 'gaozhishu.yaml')
    pay(in_data)
    # 打印查看实际数据和类型
    print("=" * 50)
    print("从 YAML 文件读取的数据:")
    print(in_data)
    print("\n数据类型:", type(in_data))
    print("\n各字段详情:")
    # for key, value in in_data.items():
    #     print(f"  {key}: '{value}' (类型：{type(value).__name__})")
    # print("=" * 50)

    result = pay(in_data)
    print("\nAPI 响应结果:", result,type(result))
