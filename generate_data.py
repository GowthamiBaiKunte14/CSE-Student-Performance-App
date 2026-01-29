import pandas as pd
import random

grades = [4.0, 3.75, 3.5, 3.25, 3.0, 2.75, 2.5, 2.25, 2.0]
problems = [2, 3, 4, 5]

rows = []

for i in range(500):
    sp = random.choice(grades)
    oop = random.choice(grades)
    ds = random.choice(grades)
    dbms = random.choice(grades)
    os = random.choice(grades)
    ai = random.choice(grades)
    ml = random.choice(grades)
    prob = random.choice(problems)

    avg_score = (sp + oop + ds + dbms + os + ai + ml) / 7

    # Performance labeling logic
    if avg_score >= 3.6 and prob >= 4:
        performance = 5
    elif avg_score >= 3.3:
        performance = 4
    elif avg_score >= 3.0:
        performance = 3
    elif avg_score >= 2.7:
        performance = 2
    else:
        performance = 1

    rows.append([sp, oop, ds, dbms, os, ai, ml, prob, performance])

df = pd.DataFrame(rows, columns=[
    "SP", "OOP", "DS", "DBMS", "OS", "AI", "ML", "Problems", "Performance"
])

df.to_csv("dataset/student_data.csv", index=False)

print("Dataset generated successfully with 500 rows")
