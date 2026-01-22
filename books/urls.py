"""
URL configuration for library project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from books import views

from books.views import DeleteBook
from books.views import SearchBook

app_name = 'books'

urlpatterns = [

   path('', views.Home.as_view(), name='home'),
   path('addbooks/', views.Addbooks.as_view(), name='addbooks'),
    path('viewbooks/', views.Viewbooks.as_view(), name='viewbooks'),
path('detail/<int:i>/', views.Details.as_view(), name='details'),

   path('delete/<int:i>/', DeleteBook.as_view(), name='delete'),
    path('edit/<int:i>/', views.EditBook.as_view(), name='edit'),
    path('search/', views.SearchBook.as_view(), name='search'),
]

