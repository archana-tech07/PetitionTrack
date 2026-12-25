from django.contrib import admin
from django.urls import path
from petitions import views
urlpatterns=[path("admin/",admin.site.urls),path("",views.home),path("submit/",views.submit_petition),path("track/",views.track_petition),path("dashboard/",views.dashboard)]
