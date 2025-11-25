from django.urls import path
from product import views

urlpatterns = [
    path('categories/', views.category_view, name='categoryView')
]
