from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Avg
from django.utils import timezone
from datetime import datetime, timedelta
from .models import IndustryProfile, QualityControl, ManufacturingRecord, RegulatoryCompliance, IndustryReport
from .forms import IndustryProfileForm, QualityControlForm, ManufacturingRecordForm, ComplianceForm, ReportForm
from drugs.models import Drug


@login_required
def industry_dashboard(request):
    """Industry staff dashboard with key metrics"""
    try:
        profile = request.user.industryprofile
    except IndustryProfile.DoesNotExist:
        messages.warning(request, 'Please complete your industry profile first.')
        return redirect('industry:profile')
    
    # Get recent quality control records
    recent_qc = QualityControl.objects.filter(tested_by=request.user)[:5]
    
    # Get recent manufacturing records
    recent_manufacturing = ManufacturingRecord.objects.filter(production_manager=request.user)[:5]
    
    # Get compliance records due for review
    due_reviews = RegulatoryCompliance.objects.filter(
        next_review_date__lte=timezone.now().date() + timedelta(days=30)
    )[:5]
    
    # Calculate statistics
    total_drugs = Drug.objects.filter(is_active=True).count()
    pending_qc = QualityControl.objects.filter(status='pending').count()
    passed_qc = QualityControl.objects.filter(status='passed').count()
    failed_qc = QualityControl.objects.filter(status='failed').count()
    
    context = {
        'profile': profile,
        'recent_qc': recent_qc,
        'recent_manufacturing': recent_manufacturing,
        'due_reviews': due_reviews,
        'total_drugs': total_drugs,
        'pending_qc': pending_qc,
        'passed_qc': passed_qc,
        'failed_qc': failed_qc,
    }
    return render(request, 'industry/dashboard.html', context)


@login_required
def industry_profile(request):
    """Display industry staff profile"""
    try:
        profile = request.user.industryprofile
    except IndustryProfile.DoesNotExist:
        messages.info(request, 'Please create your industry profile.')
        return redirect('industry:edit_profile')
    
    context = {'profile': profile}
    return render(request, 'industry/profile.html', context)


@login_required
def edit_profile(request):
    """Edit industry staff profile"""
    try:
        profile = request.user.industryprofile
    except IndustryProfile.DoesNotExist:
        profile = None
    
    if request.method == 'POST':
        form = IndustryProfileForm(request.POST, instance=profile)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('industry:profile')
    else:
        form = IndustryProfileForm(instance=profile)
    
    context = {'form': form, 'profile': profile}
    return render(request, 'industry/edit_profile.html', context)


@login_required
def quality_control_list(request):
    """List all quality control records"""
    qc_records = QualityControl.objects.filter(tested_by=request.user).select_related('drug')
    
    # Filter by status
    status_filter = request.GET.get('status')
    if status_filter:
        qc_records = qc_records.filter(status=status_filter)
    
    context = {
        'qc_records': qc_records,
        'status_filter': status_filter,
    }
    return render(request, 'industry/quality_control_list.html', context)


@login_required
def add_quality_control(request):
    """Add new quality control record"""
    if request.method == 'POST':
        form = QualityControlForm(request.POST)
        if form.is_valid():
            qc = form.save(commit=False)
            qc.tested_by = request.user
            qc.save()
            messages.success(request, 'Quality control record added successfully.')
            return redirect('industry:quality_control_detail', qc_id=qc.id)
    else:
        form = QualityControlForm()
    
    context = {'form': form}
    return render(request, 'industry/add_quality_control.html', context)


@login_required
def quality_control_detail(request, qc_id):
    """View detailed quality control record"""
    qc = get_object_or_404(QualityControl, id=qc_id)
    
    context = {'qc': qc}
    return render(request, 'industry/quality_control_detail.html', context)


@login_required
def manufacturing_records(request):
    """List manufacturing records"""
    records = ManufacturingRecord.objects.filter(production_manager=request.user).select_related('drug')
    
    context = {'records': records}
    return render(request, 'industry/manufacturing_records.html', context)


@login_required
def add_manufacturing_record(request):
    """Add new manufacturing record"""
    if request.method == 'POST':
        form = ManufacturingRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.production_manager = request.user
            record.save()
            messages.success(request, 'Manufacturing record added successfully.')
            return redirect('industry:manufacturing_records')
    else:
        form = ManufacturingRecordForm()
    
    context = {'form': form}
    return render(request, 'industry/add_manufacturing_record.html', context)


@login_required
def compliance_records(request):
    """List regulatory compliance records"""
    records = RegulatoryCompliance.objects.filter(reviewed_by=request.user).select_related('drug')
    
    context = {'records': records}
    return render(request, 'industry/compliance_records.html', context)


@login_required
def add_compliance_record(request):
    """Add new compliance record"""
    if request.method == 'POST':
        form = ComplianceForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.reviewed_by = request.user
            record.save()
            messages.success(request, 'Compliance record added successfully.')
            return redirect('industry:compliance_records')
    else:
        form = ComplianceForm()
    
    context = {'form': form}
    return render(request, 'industry/add_compliance_record.html', context)


@login_required
def industry_reports(request):
    """List industry reports"""
    reports = IndustryReport.objects.filter(generated_by=request.user)
    
    context = {'reports': reports}
    return render(request, 'industry/reports.html', context)


@login_required
def generate_report(request):
    """Generate new industry report"""
    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            report.generated_by = request.user
            report.generated_at = timezone.now()
            
            # Generate report data based on type
            if report.report_type == 'production':
                report.detailed_data = generate_production_data(report.period_start, report.period_end)
            elif report.report_type == 'quality':
                report.detailed_data = generate_quality_data(report.period_start, report.period_end)
            elif report.report_type == 'compliance':
                report.detailed_data = generate_compliance_data(report.period_start, report.period_end)
            
            report.save()
            messages.success(request, 'Report generated successfully.')
            return redirect('industry:reports')
    else:
        form = ReportForm()
    
    context = {'form': form}
    return render(request, 'industry/generate_report.html', context)


def generate_production_data(start_date, end_date):
    """Generate production data for reports"""
    records = ManufacturingRecord.objects.filter(
        production_date__range=[start_date, end_date]
    )
    
    data = {
        'total_batches': records.count(),
        'total_quantity': sum(record.quantity_produced for record in records),
        'drugs_produced': records.values('drug__name').distinct().count(),
    }
    
    return str(data)


def generate_quality_data(start_date, end_date):
    """Generate quality data for reports"""
    records = QualityControl.objects.filter(
        test_date__date__range=[start_date, end_date]
    )
    
    data = {
        'total_tests': records.count(),
        'passed_tests': records.filter(status='passed').count(),
        'failed_tests': records.filter(status='failed').count(),
        'pass_rate': (records.filter(status='passed').count() / records.count() * 100) if records.count() > 0 else 0,
    }
    
    return str(data)


def generate_compliance_data(start_date, end_date):
    """Generate compliance data for reports"""
    records = RegulatoryCompliance.objects.filter(
        last_review_date__range=[start_date, end_date]
    )
    
    data = {
        'total_reviews': records.count(),
        'compliant_records': records.filter(compliance_status=True).count(),
        'non_compliant_records': records.filter(compliance_status=False).count(),
        'compliance_rate': (records.filter(compliance_status=True).count() / records.count() * 100) if records.count() > 0 else 0,
    }
    
    return str(data)
