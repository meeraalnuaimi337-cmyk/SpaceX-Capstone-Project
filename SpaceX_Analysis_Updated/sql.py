import pandas as pd, sqlite3
from pathlib import Path
p=Path(__file__).resolve().parent; d=pd.read_csv(p/'dataset_part_2.csv'); c=sqlite3.connect(':memory:'); d.to_sql('launches',c,index=False)
queries=['SELECT DISTINCT LaunchSite FROM launches','SELECT LaunchSite, COUNT(*) AS launches, AVG(Class) AS success_rate FROM launches GROUP BY LaunchSite','SELECT MIN(PayloadMass), MAX(PayloadMass), SUM(PayloadMass) FROM launches','SELECT Serial, SUM(Class) AS successes FROM launches GROUP BY Serial ORDER BY successes DESC','SELECT substr(Date,1,4) AS year, AVG(Class) AS success_rate FROM launches GROUP BY year']
for i,q in enumerate(queries):
 r=pd.read_sql_query(q,c); print(q,r); r.to_csv(p/f'sql_{i}.csv',index=False)
