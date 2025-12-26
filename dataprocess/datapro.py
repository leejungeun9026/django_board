import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import folium
import folium
from folium import plugins
from konlpy.tag import *
from wordcloud import WordCloud

def chart_draw() :
  data = pd.read_excel("static/files/04_data1.xlsx")

  data2020_good = data["2020_good"]
  print(data2020_good)

  plt.figure(figsize=(20, 4))
  plt.plot(data2020_good, color="b", marker="o")
  plt.xlabel("Area")
  plt.ylabel("Micrometer")
  plt.title("2020 Fine Dust(pm10) Good Line Graph")
  plt.grid()

  save_path = "static/images/dust_2020.png"
  plt.savefig(save_path)
  plt.close()

  return save_path

def map_draw() :
  df = pd.read_csv('static/files/CCTV_20190917.csv')
  print(df.head())

  df1=df.loc[df['카메라대수'] >=1, :]

  popups = df1['소재지도로명주소'].tolist()

  lat_avg = np.array(df['위도'].tolist()).mean()
  lon_avg = np.array(df['경도'].tolist()).mean()

  data = np.array([df1['위도'].tolist(), df1['경도'].tolist()]).T
  print(data)

  map2 = folium.Map(location=[lat_avg, lon_avg], zoom_start=14)
  plugins.MarkerCluster(data, popups=popups).add_to(map2)

  save_path = "static/files/map.html"
  map2.save(save_path)


def wordcloud_draw() :
  df = pd.read_csv('static/files/2015.csv')
  return df
