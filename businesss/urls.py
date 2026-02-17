from django.urls import path
from . import views

urlpatterns = [
   
    path('', views.feedback, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout, name='logout'),
    path('UserProfile/', views.UserProfile, name='UserProfile'),
    path('member/', views.member, name='member'),
    path('remove_member/<int:pk>/', views.remove_member, name='remove_member'),
    path('update_member/<int:pk>/', views.update_member, name='update_member'),
    path('login_conform/<int:member_id>/', views.login_conform, name='login_conform'),
    path('newform/', views.newform, name='newform'),
    path('setup-feedback/', views.setup_feedback_view, name='setup_form'),
    path('setup-feedback/<int:pk>/', views.setup_feedback_view, name='setup_form_edit'),
    path('setup-feedback/<int:pk>/update/', views.update_feedback_form, name='update_feedback_form'),
    path('delete-feedback-form/<int:pk>/', views.delete_feedback_form, name='delete_feedback_form'),
    path('export-feedback/', views.export_view, name='export-feedback'),
    path('form/<int:form_id>/', views.form_view, name='form'),
    path('thank-you/', views.thank_you, name='thank_you'),
    path('feedback/', views.thank_you, name='feedback'),
    path('setting/', views.setting, name='setting'),
    path('feedback_f/', views.feedback, name='feedback_f'),
]
