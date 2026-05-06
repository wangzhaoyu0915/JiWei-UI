from pathlib import Path


class CasePath:
    rootpath = Path(__file__).parent.parent  #获取当前目录的位置，然后获取根目录
    datapath = rootpath / 'testdatas'  # 使用根目录拼接数据目录
    configpath = rootpath / 'configs' # 配置文件目录
    casepath = rootpath / 'testCases'
    logpath = rootpath / 'logs'


if __name__ == '__main__':
    print(CasePath.rootpath)
    print(CasePath.datapath)