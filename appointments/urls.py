from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('slots/', views.slot_list, name='slot_list'),

    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    path('book/<int:slot_id>/', views.book_appointment, name='book_appointment'),
    path('my-appointments/', views.my_appointments, name='my_appointments'),
    path('cancel/<int:appointment_id>/', views.cancel_appointment, name='cancel_appointment'),
    path('edit/<int:appointment_id>/', views.edit_appointment, name='edit_appointment'),

    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/doctors/', views.admin_doctors, name='admin_doctors'),
    path('dashboard/doctors/add/', views.admin_add_doctor, name='admin_add_doctor'),
    path('dashboard/doctors/edit/<int:doctor_id>/', views.admin_edit_doctor, name='admin_edit_doctor'),
    path('dashboard/doctors/delete/<int:doctor_id>/', views.admin_delete_doctor, name='admin_delete_doctor'),
    path('dashboard/slots/', views.admin_slots, name='admin_slots'),
    path('dashboard/slots/add/', views.admin_add_slot, name='admin_add_slot'),
    path('dashboard/slots/edit/<int:slot_id>/', views.admin_edit_slot, name='admin_edit_slot'),
    path('dashboard/slots/delete/<int:slot_id>/', views.admin_delete_slot, name='admin_delete_slot'),
    path('dashboard/appointments/', views.admin_appointments, name='admin_appointments'),
    path('dashboard/appointments/cancel/<int:appointment_id>/', views.admin_cancel_appointment, name='admin_cancel_appointment'),
    path('dashboard/users/', views.admin_users, name='admin_users'),
    path('dashboard/users/delete/<int:user_id>/', views.admin_delete_user, name='admin_delete_user'),
]