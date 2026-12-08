from django.urls import path
from .views import employee_list ,insert_employee,employee_update,employee_partial_update,employee_delete


urlpatterns = [
    
    path('employees/',employee_list,name='emp_list'),
    path('insert/',insert_employee,name='insert'),
    path('employees/<int:pk>/update/',employee_update),
    path('employees/<int:pk>/partial-update/',employee_partial_update),
    path('employees/<int:pk>/delete/',employee_delete),
]
