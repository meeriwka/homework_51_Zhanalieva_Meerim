from django.contrib import admin
from django.urls import path
from webapp.views import index_view, cat_info_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index_view, name='index'),
    path('cat/', cat_info_view, name='cat_info'),
]
