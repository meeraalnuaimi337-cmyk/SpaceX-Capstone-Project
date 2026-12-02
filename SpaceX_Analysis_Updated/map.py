import folium
from folium.plugins import MarkerCluster
import pandas as pd
from pathlib import Path
p=Path(__file__).resolve().parent; d=pd.read_csv(p/'dataset_part_2.csv')
coords={'CCAFS SLC 40':(28.561857,-80.577366),'KSC LC 39A':(28.608058,-80.603955),'VAFB SLC 4E':(34.632093,-120.610829)}
m=folium.Map(location=[32,-100],zoom_start=4); cluster=MarkerCluster().add_to(m)
for site,xy in coords.items():
 folium.CircleMarker(xy,tooltip=site,radius=9).add_to(m)
 for _,r in d[d.LaunchSite==site].iterrows(): folium.Marker(xy,popup=f'{site}: {r.Class}',icon=folium.Icon(color='green' if r.Class else 'red')).add_to(cluster)
m.save(str(p/'launch_map.html'))
