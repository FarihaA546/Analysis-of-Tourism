import respond
from django.shortcuts import render
from django.http import HttpResponse
import DEMOPROJECT
import os
import re


# from .forms import NameForm
#
# def page_objects(request):
#   if request.method == 'POST':
#     form = YourForm(request.POST)
#
#     if form.is_valid():
#       answer = form.cleaned_data['value']
from django.template import response


def hi(request):
    return render(request, 'DEMOAPP/home_page.html')


def hello(request):
    result= request.GET['Country']
    path = DEMOPROJECT.settings.MEDIA_ROOT
    ll=[]
    img_list = os.listdir(os.path.join(os.getcwd(),os.path.join("DEMOAPP",os.path.join("static","graph"))))
    for t in img_list:
        if t.startswith(result):
            ll.append(t)
    context = {"images": ll}

    return render(request, 'DEMOAPP/data_view_page.html',context)
