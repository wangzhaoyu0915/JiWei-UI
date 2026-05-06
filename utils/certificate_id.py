import random
import datetime

class IDCardGenerator:
    def generate_id_card(self):
        """
        随机生成符合规则的中国身份证号码
        """
        # 前6位：行政区划代码（使用真实的部分地区代码）
        area_codes = [
            '110101', '110102', '110105', '110106',  # 北京市
            '310101', '310104', '310105', '310106',  # 上海市
            '440101', '440103', '440104', '440106',  # 广州市
            '440301', '440303', '440304', '440305',  # 深圳市
            '330102', '330103', '330104', '330105',  # 杭州市
        ]

        # 随机选择地区码
        area_code = random.choice(area_codes)

        # 出生日期码：8位（年份：1950-2005，月份：1-12，日期：根据月份合理生成）
        year = random.randint(1950, 2005)
        month = random.randint(1, 12)

        # 处理日期，避免2月30日等情况
        if month in [1, 3, 5, 7, 8, 10, 12]:
            day = random.randint(1, 31)
        elif month in [4, 6, 9, 11]:
            day = random.randint(1, 30)
        else:  # 2月
            # 简单处理：非闰年最多28天，闰年最多29天
            if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                day = random.randint(1, 29)
            else:
                day = random.randint(1, 28)

        birth_code = f"{year:04d}{month:02d}{day:02d}"

        # 顺序码：3位
        sequence_code = f"{random.randint(0, 999):03d}"

        # 前17位
        first_17 = area_code + birth_code + sequence_code

        # 计算校验码（第18位）
        check_code = self.calculate_check_code(first_17)

        return first_17 + check_code


    def calculate_check_code(self,first_17):
        """
        根据身份证前17位计算校验码
        """
        # 权重系数
        weights = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]

        # 校验码对应表
        check_codes = ['1', '0', 'X', '9', '8', '7', '6', '5', '4', '3', '2']

        # 计算加权和
        total = sum(int(first_17[i]) * weights[i] for i in range(17))

        # 取模得到校验码
        return check_codes[total % 11]
    def validate_id_card(self,id_card):
        """
        验证身份证号码是否合法
        """
        if len(id_card) != 18:
            return False

        # 前17位必须是数字
        if not id_card[:17].isdigit():
            return False

        # 验证校验码
        expected_check_code = self.calculate_check_code(id_card[:17])
        if id_card[17].upper() != expected_check_code:
            return False

        # 验证出生日期
        try:
            birth_date = datetime.datetime.strptime(id_card[6:14], '%Y%m%d')
            # 出生日期不能晚于当前日期
            if birth_date > datetime.datetime.now():
                return False
        except ValueError:
            return False

        return True


# 使用示例
if __name__ == "__main__":
    # 生成10个身份证号码并验证
    print("生成的身份证号码：")
    # for i in range(10):
    id_card = IDCardGenerator().generate_id_card()
    print(id_card)
        # is_valid = validate_id_card(id_card)
        # print(f"{id_card} {'✓' if is_valid else '✗'}")

    # 验证已知的正确身份证号（示例，请勿使用真实身份证号）
    # test_id = "11010519491231002X"  # 这是一个符合规则的测试号码
    # print(f"\n验证测试号码: {test_id} -> {'有效' if validate_id_card(test_id) else '无效'}")