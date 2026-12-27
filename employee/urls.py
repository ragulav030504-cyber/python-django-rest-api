from django.urls import path
from . import views

urlpatterns = [
    path('employees/', views.get_employees),
    path('employees/create/', views.create_employee),
    path(
        'employees/<int:employee_id>/',
        views.update_employee,
    ),
]
