import requests
import pandas as pd
import sqlite3
import schedule
from datetime import datetime
import time

table_str = """
create table if not exists taipei(
    "mday" datetime,
    "updateTime" datetime,
    "sarea" text,
    "sno" text,
    "sna" text,
    "ar" text,
    "latitude" real,
    "longitude" real,
    "act" text,
    "Quantity" integer,
    "available_rent_bikes" integer,
    "available_return_bikes" integer,
    primary key(mday,updateTime,sno)
)

"""
sqlstr = """
insert or ignore into taipei  values(?,?,?,?,?,?,?,?,?,?,?,?);
"""

url = "https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json"
columns = [
    "mday",
    "updateTime",
    "sarea",
    "sno",
    "sna",
    "ar",
    "latitude",
    "longitude",
    "act",
    "Quantity",
    "available_rent_bikes",
    "available_return_bikes",
]


def get_ubike_opendata():
    try:
        data = requests.get(url).json()
        df = pd.DataFrame(data, columns=columns)
        df1 = df[df["act"] == "1"].copy()
        df1 = df1.dropna().drop_duplicates()

        return df1.values.tolist()
    except Exception as e:
        print(f"錯誤:{e}")

    return None


def create_table():
    conn = None
    try:
        conn = sqlite3.connect("ubikeV2.db")
        cursor = conn.cursor()
        # 建立資料表
        cursor.execute(table_str)
        conn.commit()
        print("開啟資料庫成功")
        return True
    except Exception as e:
        print(f"錯誤:{e}")
    finally:
        if conn:
            conn.close()

    return None


def write_to_db(data):
    conn = None
    try:
        conn = sqlite3.connect("ubikeV2.db")
        cursor = conn.cursor()
        # 寫入資料
        cursor.executemany(sqlstr, data)
        count = cursor.rowcount
        conn.commit()
        print(f"共寫入{count}筆資料")
        return count
    except Exception as e:
        print(f"錯誤:{e}")
    finally:
        if conn:
            conn.close()

    return None


def job():
    print(f"更新時間:{datetime.now()}")
    data = get_ubike_opendata()
    write_to_db(data)


def init():
    # 建立資料表
    create_table()
    # 運行第一次
    job()
    # 註冊排程
    schedule.every(3).minutes.do(job)


try:
    init()
    while True:
        schedule.run_pending()
        time.sleep(1)
except KeyboardInterrupt:
    print("排程強制結束..")

print(f"結束時間:{datetime.now()}")
