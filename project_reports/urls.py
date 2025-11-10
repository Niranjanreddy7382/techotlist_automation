from django.urls import path
from django.contrib.auth import views as auth_views
from .views import *
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('register/', register_user, name='register'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    # Single unified endpoint for running tests
    path('run-tests-marketer/', run_tests_marketer, name='run_tests_marketer'),
    path('run-tests-recruiter/', run_tests_recruiter, name='run_tests_recruiter'),
    path('run-tests-admin/', run_tests_admin, name='run_tests_admin'),
    path('delete-report/<int:test_id>/', delete_report, name='delete_report'),
    path('test-summary/', test_summary, name='test_summary'), 
    path('reports/', ReportsListView.as_view(), name='reports_list'),
    path('reports/<int:report_id>/', ReportDetailView.as_view(), name='report_view'),
    path('dashboard/reports/<str:filename>/', report_html_view, name='report_html'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
