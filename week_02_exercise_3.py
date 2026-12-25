# week_02_exercise_3.py - 課後練習 3：爬取臺灣銀行本日牌告匯率並存成 YYYYMMDD.xlsx（與 CSV）
# 來源：https://rate.bot.com.tw/xrt?Lang=zh-TW

from datetime import date
from io import StringIO
from pathlib import Path

import pandas as pd
import requests

URL = "https://rate.bot.com.tw/xrt?Lang=zh-TW"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week02)"
}


def main():
    resp = requests.get(URL, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    resp.encoding = "utf-8"
    print(f"[OK] {URL}（狀態碼 {resp.status_code}）")

    tables = pd.read_html(StringIO(resp.text))
    df = tables[0]

    print("欄名型態：", type(df.columns).__name__)

    df_arr = df.values
    # 取得前 5 欄並移除可能的表頭列（若第一列為字串說明列）
    if len(df_arr) > 0 and "幣別" in str(df_arr[0, 0]):
        df_arr = df_arr[1:, :5]
    else:
        df_arr = df_arr[:, :5]

    df_clean = pd.DataFrame(
        df_arr,
        columns=[
            "幣別",
            "現金匯率_本行買入",
            "現金匯率_本行賣出",
            "即期匯率_本行買入",
            "即期匯率_本行賣出",
        ],
    )
    # 去掉幣別欄中重複出現的幣別名稱（例如 "美金 (USD) 美金 (USD)"）
    df_clean["幣別"] = (
        df_clean["幣別"]
        .astype(str)
        .str.replace(r"(.+?)\s+\1", r"\1", regex=True)
        .str.strip()
    )

    today_str = date.today().strftime("%Y%m%d")
    xlsx_path = Path(__file__).with_name(f"{today_str}.xlsx")
    csv_path = Path(__file__).with_name(f"{today_str}_output.csv")

    df_clean.to_excel(xlsx_path, index=False)
    df_clean.to_csv(csv_path, index=False, encoding="utf-8-sig")

    print(f"[OK] 已存檔：{xlsx_path.name} 與 {csv_path.name}（共 {len(df_clean)} 筆）")
    print(df_clean.head().to_string(index=False))


if __name__ == "__main__":
    main()
