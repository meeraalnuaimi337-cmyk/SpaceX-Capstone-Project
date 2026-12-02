import pandas as pd, sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent
d=pd.read_csv(p/"dataset_part_2.csv")
c=sqlite3.connect(":memory:"); d.to_sql("launches",c,index=False)
queries={'Landing outcomes': 'SELECT Outcome, COUNT(*) AS launches FROM launches GROUP BY Outcome ORDER BY launches DESC', 'Payload by site': 'SELECT LaunchSite, ROUND(SUM(PayloadMass),2) AS total_kg, ROUND(AVG(PayloadMass),2) AS mean_kg FROM launches GROUP BY LaunchSite', 'First successful landing': 'SELECT Date, LaunchSite, Serial FROM launches WHERE Class=1 ORDER BY Date LIMIT 1', 'Successful drone landings': "SELECT COUNT(*) AS launches FROM launches WHERE Outcome='True ASDS'", 'Monthly outcomes': 'SELECT substr(Date,6,2) AS month, COUNT(*) AS launches, ROUND(100*AVG(Class),1) AS success_pct FROM launches GROUP BY month ORDER BY month', 'Maximum payload flights': 'SELECT Date, Serial, PayloadMass FROM launches WHERE PayloadMass=(SELECT MAX(PayloadMass) FROM launches)'}
for i,(name,q) in enumerate(queries.items()):
 r=pd.read_sql_query(q,c); print(name,r); r.to_csv(p/f"extra_sql_{i}.csv",index=False)
