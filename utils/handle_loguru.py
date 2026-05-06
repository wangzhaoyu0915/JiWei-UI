#!/usr/bin/env python
# -*- coding:utf-8 -*-
# Author:  wuxianfeng
# Company: songqin
# FileName:    handle_loguru.py
# CreateTime:    2023-10-30 下午 8:41
import logging
import sys
from configparser import ConfigParser
from utils.handle_path import CasePath
from time import strftime

try:
    from loguru import logger
except ModuleNotFoundError:
    logger = None


class PropagateHandler(logging.Handler):
    def emit(self, record):
        logging.getLogger(record.name).handle(record)


class MyLog():
    __instance = None  # 单例实现
    __call_flag = True  # 控制init调用，如果调用过就不再调用

    def __new__(cls, *args, **kwargs):
        if not cls.__instance:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    # def __init__(self):
    def get_log(self):
        if self.__call_flag:  # 看是否调用过
            curdate = strftime('%Y%m%d_%H%M%S')
            cfg = ConfigParser()  # 标准库ConfigParser读取ini文件
            cfg.read(CasePath.configpath / 'loguru.ini', encoding='utf-8')
            CasePath.logpath.mkdir(parents=True, exist_ok=True)

            if logger is None:
                fallback_logger = logging.getLogger('autotest')
                fallback_logger.setLevel(cfg.get('log', 'level'))
                fallback_logger.handlers.clear()
                log_file = CasePath.logpath / f'casebill_{curdate}.log'
                log_format = logging.Formatter('%(asctime)s,%(module)s.%(funcName)s(line:%(lineno)d),%(levelname)s||%(message)s')

                file_handler = logging.FileHandler(log_file, encoding='utf-8')
                file_handler.setFormatter(log_format)
                file_handler.setLevel(cfg.get('log', 'level'))
                fallback_logger.addHandler(file_handler)

                console_handler = logging.StreamHandler(sys.stdout)
                console_handler.setFormatter(log_format)
                console_handler.setLevel(cfg.get('log', 'level'))
                fallback_logger.addHandler(console_handler)

                self.__call_flag = False
                return fallback_logger

            logger.remove(handler_id=None)  # 关闭console输出
            logger.add(CasePath.logpath / f'casebill_{curdate}.log',  # 日志存放位置
                       retention=cfg.get('log', 'retention'),  # 清理
                       # cfg.get(section,key)==>value
                       rotation=cfg.get('log', 'rotation'),  # 循环 达到指定大小后建立新的日志
                       format=cfg.get('log', 'format'),  # 日志输出格式
                       compression=cfg.get('log', 'compression'),
                       level=cfg.get('log', 'level'))  # 日志级别
            logger.add(sys.stdout,
                       format=cfg.get('log', 'format'),
                       level=cfg.get('log', 'level'))
            # logger.add(PropogateHandler(),
            #            format="{time:YYYY-MM-DD at HH:mm:ss} | {message}")
            self.__call_flag = False  # 如果调用过就置为False
        return logger


log = MyLog().get_log()

if __name__ == '__main__':
    log.error('hello')
