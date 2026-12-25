# week_02_exercise_4.py - 課堂練習 4：用 try/except 跳過空字串缺漏值，統計有效個數與總和

scores = ["80", "90", "", "", "60", "100"]

total, valid = 0, 0
for s in scores:
    try:
        total += int(s)  # 空字串轉數字會丟 ValueError
        valid += 1
    except ValueError:
        continue

print(f"有效 {valid} 筆，總計 = {total}")
