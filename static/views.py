from django.shortcuts import render
from django.views.generic import TemplateView

class HomeView(TemplateView):
    template_name = "static/home.html"
    extra_context = {"message": "Welcome to Static Website!",}

class AboutView(TemplateView):
    template_name = "static/about.html"
    extra_context = {"info": "This site was built using Django TemplateView.","creator":"AmirlanCorp 2026. All rights reserved."}
# Create your views here.
