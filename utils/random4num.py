# coding: utf-8
# File_name: random9num
# Date: 2025-06-30
from random import randint

class Random4Num:
    def retrunum(self):
        num = ''
        for i in range(4):
            num = num + str(randint(1, 9))
        return num

if __name__ == '__main__':
    print(randint(1, 15))
