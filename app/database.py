import pymysql
import os


def get_connection():
    return pymysql.connect(
        host="localhost",      # MySQL 主机地址
        user="root",      # MySQL 用户名
        password=os.environ["MYSQL_PASSWORD"],  # 先从环境变量读取
        database="expense_tracker",
        cursorclass=pymysql.cursors.DictCursor,
    )