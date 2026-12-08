from django.urls import path
from .views import StudentListCreateAPIView,StudentsDetailAPIView


urlpatterns = [
    
    path('cbv/students',StudentListCreateAPIView.as_view()),
    path('cbv/students/<int:pk>/',StudentsDetailAPIView.as_view())
]

