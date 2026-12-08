from pathlib import Path
from dotenv import load_dotenv
import os
import pymysql

BACKEND_DIR=Path(__file__).parents[1]
load_dotenv(BACKEND_DIR / ".env", override=True)

def get_connection():
    return pymysql.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE"),
        port=int("3306"),
        cursorclass=pymysql.cursors.DictCursor
    )
