from django.urls import path
from .views import StudentListAPIView

from .views import (
    StudentListView,
    StudentDetailView,
    StudentCreateView,
    StudentUpdateView,
    StudentDeleteView
)

urlpatterns = [
    path('', StudentListView.as_view(), name='student_list'),

    path('add/', StudentCreateView.as_view(), name='student_add'),

    path('<int:pk>/', StudentDetailView.as_view(), name='student_detail'),

    path('<int:pk>/edit/', StudentUpdateView.as_view(), name='student_edit'),

    path('<int:pk>/delete/', StudentDeleteView.as_view(), name='student_delete'),
    path('api/', StudentListAPIView.as_view(), name='student_api'),
]