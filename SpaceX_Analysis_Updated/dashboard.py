import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px
from pathlib import Path
d=pd.read_csv(Path(__file__).with_name('dataset_part_2.csv')); app=Dash(__name__)
app.layout=html.Div([html.H1('Falcon 9 landing outcomes'),dcc.Dropdown(['All']+sorted(d.LaunchSite.unique()),'All',id='site'),dcc.Graph(id='pie'),dcc.Graph(id='scatter')])
@app.callback(Output('pie','figure'),Output('scatter','figure'),Input('site','value'))
def update(site):
 s=d if site=='All' else d[d.LaunchSite==site]; s=s.assign(Outcome=s.Class.map({0:'Failure',1:'Success'})); return px.pie(s,names='Outcome'),px.scatter(s,x='PayloadMass',y='Class',color='Outcome')
if __name__=='__main__': app.run(debug=False)
