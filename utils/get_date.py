# data:2026/3/25
# file:get_date
# Author:Stella
import datetime
class DateUtils:
    def get_current_date(self):
        """
        获取当前 8 位日期，格式：YYYYMMDD
        """
        return datetime.datetime.now().strftime('%Y%m%d')

if __name__ == '__main__':
    print(DateUtils().get_current_date())