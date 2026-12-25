# Week 02：Python 程式設計基礎

崑山科技大學資訊工程學系 第115學年度 第1學期｜Python 爬蟲實務應用

## 練習清單
- **課堂練習 1**（`exercise_1_requirements.txt`）：重建前人專案虛擬環境之指定套件版本（`Python 3.14`）
  ```bash
  py -3.14 -m venv .venv
  .venv\Scripts\activate
  python --version
  pip install -r exercise_1_requirements.txt
  pip list
  ```
- **課後練習 2**（`week_02_exercise_2.py`）：爬取 ScrapeThisSite 冰球隊伍統計表 → `hockey_teams.xlsx`
- **課後練習 3**（`week_02_exercise_3.py`）：爬取臺灣銀行本日牌告匯率 → `YYYYMMDD.xlsx` 與 `YYYYMMDD_output.csv`
- **課堂練習 4**（`week_02_exercise_4.py`）：以 `try / except ValueError` 跳過空字串，印出 `有效 4 筆，總計 = 330`
