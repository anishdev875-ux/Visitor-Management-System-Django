from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Main Dashboards & Analytics
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('analytics/', views.analytics, name='analytics'),

    # Visitor CRUD
    path('register/', views.register_visitor, name='register'),
    path('visitors/', views.visitor_list, name='visitor_list'),
    path('visitor/<int:id>/', views.visitor_detail, name='visitor_detail'),
    path('update/<int:id>/', views.update_visitor, name='update_visitor'),
    path('delete/<int:id>/', views.delete_visitor, name='delete_visitor'),

    # Approvals
    path('approve/<int:id>/', views.approve_visitor, name='approve_visitor'),
    path('reject/<int:id>/', views.reject_visitor, name='reject_visitor'),

    # Gate Actions
    path('check-in/<int:id>/', views.check_in_visitor, name='check_in_visitor'),
    path('check-out/<int:id>/', views.check_out_visitor, name='check_out_visitor'),
    path('visitor-pass/<int:id>/', views.visitor_pass, name='visitor_pass'),

    # Reports
    path('report/', views.visitor_report, name='visitor_report'),
    
]

# This is required to serve uploaded images (Visitor Photos) during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)