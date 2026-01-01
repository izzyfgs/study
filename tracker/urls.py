from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),  # ← add this
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('welcome/', views.welcome_page, name='welcome'),
    path('add/', views.add_record, name='add_record'),
    path('records/', views.view_records, name='view_records'),
    path('record/edit/<int:record_id>/', views.edit_record, name='edit_record'),
    path('record/delete/<int:record_id>/', views.delete_record, name='delete_record'),
    path('profile/update/', views.update_profile_picture, name='update_profile_picture'),
    path('profile/remove/', views.remove_profile_picture, name='remove_profile_picture'),
    path('verify/<uidb64>/<token>/', views.verify_account, name='verify_account')

]
