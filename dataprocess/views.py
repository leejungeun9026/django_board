from django.shortcuts import render

from dataprocess.datapro import *

# Create your views here.
def dashboard(request):
  return render(request, 'dataprocess/partials/dashboard.html')

def statistics(request):
  return render(request, 'dataprocess/statistics.html')

def charts(request):
  img_path = chart_draw()
  return render(request, 'dataprocess/charts.html', {'chart_img':img_path})

def map_view(request):
  map_draw()
  return render(request, 'dataprocess/map.html')

def wordcloud(request):
  return render(request, 'dataprocess/wordcloud.html')