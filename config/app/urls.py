from django.urls import path
from .views import *

urlpatterns = [
    path("", home, name='home'),
    path("category/<int:category_id>/", service_by_category, name='service_by_category'),
    path("service/<int:pk>/", service_detail, name='service_detail'),
    path("mechanic/<int:pk>/", mechanic_detail, name='mechanic_detail'),
    path('create_service/', create_service, name='create_service'),
    path('create_category/', create_category, name='create_category'),
    path('create_mechanic/', create_mechanic, name='create_mechanic'),
]