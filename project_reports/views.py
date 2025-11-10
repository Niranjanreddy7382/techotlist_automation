from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
import subprocess
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Report, Video, TestResult
import os
import json
from django.conf import settings
import time
from django.views.generic import ListView, DetailView, TemplateView



# Dashboard view remains the same
@login_required
def dashboard(request):
    reports = Report.objects.all().order_by('-created_at')  # Get all reports, latest first

    # Count statuses for the pie chart
    completed_count = Report.objects.filter(status="success").count()
    failed_count = Report.objects.filter(status="failed").count()
    error_count = Report.objects.filter(status="error").count()

    return render(request, "project_reports/dashboard.html", {
        "reports": reports,
        "completed_count": completed_count,
        "failed_count": failed_count,
        "error_count": error_count
    })

def register_user(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'project_reports/register.html', {'form': form})

def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("dashboard")
    else:
        form = AuthenticationForm()
    return render(request, 'project_reports/login.html', {'form': form})

@login_required
def user_logout(request):
    logout(request)
    return redirect("login")

@csrf_exempt
@login_required
def run_tests_marketer(request):
    if request.method == "POST":
        # Ensure the reports directory exists
        # import pdb;pdb.set_trace();
        reports_dir = os.path.join(settings.MEDIA_ROOT, "reports")
        os.makedirs(reports_dir, exist_ok=True)

        # Define report path and URL for marketer test
        report_path = os.path.join(reports_dir, "report_marketer.html")
        report_url = "reports/report_marketer.html"

        # Create a new report record with status "running"
        report = Report.objects.create(title="Techotlist Marketer", status="running", file=report_url)

        try:
            # Run the marketer test file using pytest
            result = subprocess.run(
                ["pytest", "project_reports/tests/selenium/test_marketer.py", "--html", report_path], "--self-contained-html",
                capture_output=True, text=True
            )
            # Update report status based on return code
            report.status = "success" if result.returncode == 0 else "failed"
        except Exception as e:
            report.status = "failed"
            print(f"Error running marketer test: {e}")

        report.save()
        return JsonResponse({"status": report.status})
    
    return JsonResponse({"error": "Invalid request"}, status=400)


@csrf_exempt
@login_required
def run_tests_recruiter(request):
    if request.method == "POST":
        # Ensure the reports directory exists
        reports_dir = os.path.join(settings.MEDIA_ROOT, "reports")
        os.makedirs(reports_dir, exist_ok=True)

        #ist = pytz.timezone('Asia/Kolkata')
        #now_ist = datetime.now(ist).strftime("%Y-%m-%d_%H-%M-%S")

        # Define report path and URL for recruiter test
        report_path = os.path.join(reports_dir, "report_recruiter.html")
        report_url = "reports/report_recruiter.html"

        # Create a new report record with status "running"
        report = Report.objects.create(title="Techotlist Recruiter Report", status="running", file=report_url)

        try:
            # Run the recruiter test file using pytest
            result = subprocess.run(
                ["pytest", "project_reports/tests/selenium/test_recruiter.py", "--html", report_path, "--self-contained-html"],
                capture_output=True, text=True
            )
            # Update report status based on return code
            report.status = "success" if result.returncode == 0 else "failed"
        except Exception as e:
            report.status = "failed"
            print(f"Error running recruiter test: {e}")

        report.save()
        return JsonResponse({"status": report.status})
    
    return JsonResponse({"error": "Invalid request"}, status=400)


@csrf_exempt
@login_required
def run_tests_admin(request):
    if request.method == "POST":
        # Ensure the reports directory exists
        reports_dir = os.path.join(settings.MEDIA_ROOT, "reports")
        os.makedirs(reports_dir, exist_ok=True)

        # Define report path and URL for recruiter test
        report_path = os.path.join(reports_dir, "report_admin.html")
        report_url = "reports/report_admin.html"

        # Create a new report record with status "running"
        report = Report.objects.create(title="Techotlist Admin", status="running", file=report_url)

        try:
            # Run the recruiter test file using pytest
            result = subprocess.run(
                ["pytest", "project_reports/tests/selenium/test_admin.py", "--html", report_path, "--self-contained-html"],
                capture_output=True, text=True
            )
            # Update report status based on return code
            report.status = "success" if result.returncode == 0 else "failed"
        except Exception as e:
            report.status = "failed"
            print(f"Error running admin test: {e}")

        report.save()
        return JsonResponse({"status": report.status})
    
    return JsonResponse({"error": "Invalid request"}, status=400)


def delete_report(request, test_id):
    if request.method == "DELETE":
        report = get_object_or_404(Report, id=test_id)

        # Delete the file from storage
        report_path = os.path.join(settings.MEDIA_ROOT, report.file.name)
        if os.path.exists(report_path):
            os.remove(report_path)

        report.delete()
        return JsonResponse({"message": "Report deleted successfully", "status": "deleted"})

    return JsonResponse({"error": "Invalid request"}, status=400)

def test_summary(request):
    passed = Report.objects.filter(status="success").count()
    failed = Report.objects.filter(status="failed").count()
    errors = Report.objects.filter(status="error").count()

    return JsonResponse({"passed": passed, "failed": failed, "errors": errors})

class ReportsListView(ListView):
    model = Report
    template_name = "project_reports/reports_list.html"
    context_object_name = "reports"

class ReportDetailView(DetailView):
    model = Report
    template_name = "project_reports/report.html"
    context_object_name = "report"

    def get_object(self, queryset=None):
        return get_object_or_404(Report, id=self.kwargs['report_id'])

def report_html_view(request, filename):
    # Assuming reports are stored in a folder within MEDIA_ROOT
    report_path = os.path.join(settings.MEDIA_ROOT, 'reports', filename)
    
    if os.path.exists(report_path):
        with open(report_path, 'r') as file:
            return HttpResponse(file.read(), content_type='text/html')
    else:
        return HttpResponse("Report not found", status=404)
