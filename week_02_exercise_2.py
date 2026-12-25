# week_02_exercise_2.py - 課後練習 2：爬取 ScrapeThisSite 冰球隊伍統計表並存成 hockey_teams.xlsx
# 來源：https://www.scrapethissite.com/pages/forms/

from io import StringIO
from pathlib import Path

import pandas as pd
import requests

URL = "https://www.scrapethissite.com/pages/forms/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week02)"
}
OUT_XLSX = Path(__file__).with_name("hockey_teams.xlsx")


def main():
    resp = requests.get(URL, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    print(f"[OK] {URL}（狀態碼 {resp.status_code}）")

    tables = pd.read_html(StringIO(resp.text))
    if not tables:
        raise RuntimeError("網頁中找不到表格")

    df = tables[0]
    df.to_excel(OUT_XLSX, index=False)
    print(f"[OK] 已存檔：{OUT_XLSX.name}（shape={df.shape}）")
    print(df.head().to_string(index=False))


if __name__ == "__main__":
    main()
