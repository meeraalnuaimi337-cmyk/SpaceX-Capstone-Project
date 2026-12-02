from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
P=Path(__file__).resolve().parent; O=P/'results'; O.mkdir(exist_ok=True)
base='https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/'
def load(name,url):
 p=P/name
 if not p.exists(): pd.read_csv(url).to_csv(p,index=False)
 return pd.read_csv(p)
d=load('dataset_part_2.csv',base+'datasets/dataset_part_2.csv')
print(d.shape,d.isna().sum()); d['PayloadMass']=d.PayloadMass.fillna(d.PayloadMass.mean()); d['Year']=pd.to_datetime(d.Date).dt.year
for i,(x,y) in enumerate([('FlightNumber','LaunchSite'),('PayloadMass','LaunchSite'),('FlightNumber','Orbit'),('PayloadMass','Orbit')]):
 g=sns.catplot(data=d,x=x,y=y,hue='Class',height=4,aspect=1.7); g.savefig(O/f'scatter{i}.png'); plt.close('all')
for c in ['Orbit','Year','LaunchSite']:
 s=d.groupby(c).Class.mean(); ax=s.plot(kind='line' if c=='Year' else 'bar',ylim=(0,1),ylabel='Landing success rate',title=c); ax.figure.tight_layout(); ax.figure.savefig(O/f'{c}.png'); plt.close('all'); s.to_csv(O/f'{c}.csv')
cols=['FlightNumber','PayloadMass','Orbit','LaunchSite','Flights','GridFins','Reused','Legs','LandingPad','Block','ReusedCount','Serial']
X=pd.get_dummies(d[cols],columns=['Orbit','LaunchSite','LandingPad','Serial']).astype(float); y=d.Class
xt,xs,yt,ys=train_test_split(X,y,test_size=.2,random_state=2,stratify=y)
models={'Logistic regression':(LogisticRegression(max_iter=2000),{'logisticregression__C':[.01,.1,1,10]}),'SVM':(SVC(),{'svc__C':[.1,1,10],'svc__kernel':['linear','rbf','sigmoid']}),'Decision tree':(DecisionTreeClassifier(random_state=42),{'decisiontreeclassifier__max_depth':[2,4,6,None]}),'KNN':(KNeighborsClassifier(),{'kneighborsclassifier__n_neighbors':[3,5,7]})}
rows=[]; fits={}
for name,(m,params) in models.items():
 g=GridSearchCV(make_pipeline(StandardScaler(),m),params,cv=StratifiedKFold(5,shuffle=True,random_state=42)); g.fit(xt,yt); fits[name]=g; rows.append([name,g.best_score_,g.score(xs,ys),str(g.best_params_)])
r=pd.DataFrame(rows,columns=['Model','CV accuracy','Test accuracy','Parameters']); r.to_csv(O/'models.csv',index=False); best=r.sort_values('CV accuracy',ascending=False).iloc[0].Model
ConfusionMatrixDisplay.from_predictions(ys,fits[best].predict(xs)); plt.title(best); plt.savefig(O/'confusion.png'); plt.close(); print(r)
