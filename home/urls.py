from django.urls import path
from .views import OquvmarkazListCreateView, OquvmarkazDetailView

urlpatterns = [
    path('', OquvmarkazListCreateView.as_view(), name='oquvmarkaz-list'),
    path('detail/<int:pk>/', OquvmarkazDetailView.as_view(), name='oquvmarkaz-detail'),
]
