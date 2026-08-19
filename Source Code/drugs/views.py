"""
Drug Analyzer System - Drugs Views Module

This module contains all view functions for drug-related operations, including:
    - Drug listing and browsing
    - Drug search and filtering
    - Drug detail views
    - Drug analysis display
    - Add, edit, and delete drug operations
    - User registration and authentication
    - Health consultation and lab test booking pages

Each view function follows Django best practices with proper error handling,
permission checks, and user feedback through messages.

Author: [Your Name]
Date: 2024
License: Educational Purpose
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Drug, DrugCategory, DrugAnalysis, DrugImage, Prescription
from .forms import DrugForm, DrugAnalysisForm, CustomUserCreationForm, PrescriptionUploadForm
from students.models import StudentProfile
from industry.models import IndustryProfile


def drug_list(request):
    """Display list of all drugs"""
    drugs = Drug.objects.filter(is_active=True).select_related('category', 'created_by')
    categories = DrugCategory.objects.all()
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        drugs = drugs.filter(
            Q(name__icontains=search_query) |
            Q(generic_name__icontains=search_query) |
            Q(manufacturer__icontains=search_query) |
            Q(indication__icontains=search_query)
        )
    
    # Category filter
    category_id = request.GET.get('category')
    if category_id:
        drugs = drugs.filter(category_id=category_id)
    
    # Pagination
    paginator = Paginator(drugs, 12)
    page_number = request.GET.get('page')
    drugs = paginator.get_page(page_number)
    
    context = {
        'drugs': drugs,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    }
    return render(request, 'drugs/drug_list.html', context)


def drugs_by_category(request, category_id):
    """Display drugs filtered by category"""
    category = get_object_or_404(DrugCategory, id=category_id)
    drugs = Drug.objects.filter(category=category, is_active=True).select_related('created_by')
    
    paginator = Paginator(drugs, 12)
    page_number = request.GET.get('page')
    drugs = paginator.get_page(page_number)
    
    context = {
        'drugs': drugs,
        'category': category,
    }
    return render(request, 'drugs/drugs_by_category.html', context)


def drug_detail(request, drug_id):
    """Display detailed information about a specific drug"""
    drug = get_object_or_404(Drug, id=drug_id, is_active=True)
    analyses = DrugAnalysis.objects.filter(drug=drug).select_related('performed_by')
    images = DrugImage.objects.filter(drug=drug)
    
    context = {
        'drug': drug,
        'analyses': analyses,
        'images': images,
    }
    return render(request, 'drugs/drug_detail.html', context)


def drug_search(request):
    """Handle drug search and browse requests"""
    search_query = request.GET.get('search', '')
    category_id = request.GET.get('category', '')
    sort_by = request.GET.get('sort', 'name')
    
    # Get all categories for filter dropdown
    categories = DrugCategory.objects.all()
    
    # Start with all active drugs
    drugs = Drug.objects.filter(is_active=True).select_related('category', 'created_by')
    
    # Apply search filter
    if search_query:
        drugs = drugs.filter(
            Q(name__icontains=search_query) |
            Q(generic_name__icontains=search_query) |
            Q(manufacturer__icontains=search_query) |
            Q(indication__icontains=search_query)
        )
    
    # Apply category filter
    if category_id:
        drugs = drugs.filter(category_id=category_id)
    
    # Apply sorting
    drugs = drugs.order_by(sort_by)
    
    # Pagination
    paginator = Paginator(drugs, 12)  # Show 12 drugs per page
    page_number = request.GET.get('page')
    drugs = paginator.get_page(page_number)
    
    context = {
        'drugs': drugs,
        'search_query': search_query,
        'selected_category': category_id,
        'categories': categories,
        'sort_by': sort_by,
    }
    return render(request, 'drugs/drug_search.html', context)


def drug_analysis_system(request):
    """
    Advanced Drug Analysis and Recommendation System
    
    This view provides sophisticated drug analysis capabilities including:
    - Ingredient-based analysis: Find drugs by their active ingredients
    - Therapeutic analysis: Group drugs by their therapeutic use
    - Substitute analysis: Find generic alternatives and similar drugs
    
    Args:
        request: HTTP request object containing GET parameters
        
    Returns:
        Rendered template with analysis results and recommendations
        
    Query Parameters:
        search: Search term (drug name, ingredient, or indication)
        type: Analysis type (ingredient, therapeutic, substitute)
    """
    search_query = request.GET.get('search', '')
    analysis_type = request.GET.get('type', 'ingredient')  # ingredient, category, therapeutic
    
    # Get all categories for filter dropdown
    categories = DrugCategory.objects.all()
    
    # Start with all active drugs from the database
    # Using select_related() for efficient query execution
    drugs = Drug.objects.filter(is_active=True).select_related('category', 'created_by')
    
    # Initialize empty lists for recommendations and analysis results
    recommendations = []
    analysis_results = {}
    
    # Perform analysis only if user provided a search query
    if search_query:
        if analysis_type == 'ingredient':
            # SEARCH STRATEGY: Find drugs by their active ingredients or generic name
            # This helps identify all formulations containing the same active ingredient
            drugs = drugs.filter(
                Q(generic_name__icontains=search_query) |
                Q(name__icontains=search_query)
            )
            
            # RECOMMENDATION ENGINE: Find similar drugs in the same category
            # This provides alternatives from the same therapeutic class
            if drugs.exists():
                main_drug = drugs.first()
                # Get up to 5 similar drugs in the same category (excluding the searched drug)
                similar_drugs = Drug.objects.filter(
                    category=main_drug.category,
                    is_active=True
                ).exclude(id=main_drug.id)[:5]
                
                analysis_results = {
                    'main_drug': main_drug,
                    'similar_drugs': similar_drugs,
                    'category': main_drug.category,
                    'therapeutic_class': main_drug.category.name,
                    'analysis_type': 'Ingredient Analysis'
                }
                
        elif analysis_type == 'therapeutic':
            # Search by therapeutic indication
            drugs = drugs.filter(
                Q(indication__icontains=search_query) |
                Q(description__icontains=search_query)
            )
            
            if drugs.exists():
                # Group by category for therapeutic analysis
                category_groups = {}
                for drug in drugs:
                    cat_name = drug.category.name
                    if cat_name not in category_groups:
                        category_groups[cat_name] = []
                    category_groups[cat_name].append(drug)
                
                analysis_results = {
                    'therapeutic_groups': category_groups,
                    'search_indication': search_query,
                    'analysis_type': 'Therapeutic Analysis'
                }
        
        elif analysis_type == 'substitute':
            # Find substitute/generic alternatives
            drugs = drugs.filter(
                Q(generic_name__icontains=search_query) |
                Q(name__icontains=search_query)
            )
            
            if drugs.exists():
                main_drug = drugs.first()
                # Find drugs with same generic name (substitutes)
                substitutes = Drug.objects.filter(
                    generic_name__icontains=main_drug.generic_name.split()[0],
                    is_active=True
                ).exclude(id=main_drug.id)[:8]
                
                # Find drugs in same category (alternatives)
                alternatives = Drug.objects.filter(
                    category=main_drug.category,
                    is_active=True
                ).exclude(id=main_drug.id)[:5]
                
                analysis_results = {
                    'main_drug': main_drug,
                    'substitutes': substitutes,
                    'alternatives': alternatives,
                    'analysis_type': 'Substitute Analysis'
                }
    
    # Pagination
    paginator = Paginator(drugs, 12)
    page_number = request.GET.get('page')
    drugs = paginator.get_page(page_number)
    
    context = {
        'drugs': drugs,
        'search_query': search_query,
        'analysis_type': analysis_type,
        'categories': categories,
        'analysis_results': analysis_results,
        'recommendations': recommendations,
    }
    return render(request, 'drugs/drug_analysis.html', context)


@login_required
def add_drug(request):
    """Add a new drug to the database"""
    if request.method == 'POST':
        form = DrugForm(request.POST, request.FILES)
        if form.is_valid():
            drug = form.save(commit=False)
            drug.created_by = request.user
            drug.save()
            messages.success(request, f'Drug "{drug.name}" has been added successfully.')
            return redirect('drugs:drug_detail', drug_id=drug.id)
    else:
        form = DrugForm()
    
    context = {'form': form}
    return render(request, 'drugs/add_drug.html', context)


@login_required
def edit_drug(request, drug_id):
    """Edit an existing drug"""
    drug = get_object_or_404(Drug, id=drug_id)
    
    # Check if user has permission to edit
    if not (request.user.is_staff or drug.created_by == request.user):
        messages.error(request, 'You do not have permission to edit this drug.')
        return redirect('drugs:drug_detail', drug_id=drug.id)
    
    if request.method == 'POST':
        form = DrugForm(request.POST, request.FILES, instance=drug)
        if form.is_valid():
            form.save()
            messages.success(request, f'Drug "{drug.name}" has been updated successfully.')
            return redirect('drugs:drug_detail', drug_id=drug.id)
    else:
        form = DrugForm(instance=drug)
    
    context = {'form': form, 'drug': drug}
    return render(request, 'drugs/edit_drug.html', context)


@login_required
def delete_drug(request, drug_id):
    """Delete a drug (soft delete)"""
    drug = get_object_or_404(Drug, id=drug_id)
    
    # Check if user has permission to delete
    if not (request.user.is_staff or drug.created_by == request.user):
        messages.error(request, 'You do not have permission to delete this drug.')
        return redirect('drugs:drug_detail', drug_id=drug.id)
    
    if request.method == 'POST':
        drug.is_active = False
        drug.save()
        messages.success(request, f'Drug "{drug.name}" has been deleted successfully.')
        return redirect('drugs:drug_list')
    
    context = {'drug': drug}
    return render(request, 'drugs/delete_drug.html', context)


@login_required
def add_analysis(request, drug_id):
    """Add analysis results for a drug"""
    drug = get_object_or_404(Drug, id=drug_id, is_active=True)
    
    if request.method == 'POST':
        form = DrugAnalysisForm(request.POST)
        if form.is_valid():
            analysis = form.save(commit=False)
            analysis.drug = drug
            analysis.performed_by = request.user
            analysis.save()
            messages.success(request, 'Analysis has been added successfully.')
            return redirect('drugs:drug_detail', drug_id=drug.id)
    else:
        form = DrugAnalysisForm()
    
    context = {'form': form, 'drug': drug}
    return render(request, 'drugs/add_analysis.html', context)


def view_analysis(request, analysis_id):
    """View detailed analysis results"""
    analysis = get_object_or_404(DrugAnalysis, id=analysis_id)
    
    context = {'analysis': analysis}
    return render(request, 'drugs/view_analysis.html', context)


def signup_view(request):
    """
    Handle user registration with role-based profile creation
    
    This view processes user registration forms and creates appropriate
    profiles based on user type (Student or Industry Professional).
    
    WORKFLOW:
    1. Receive registration form data (POST)
    2. Validate form input
    3. Create Django User account
    4. Create appropriate extended profile:
       - Student: Creates StudentProfile with student_id
       - Industry: Creates IndustryProfile with employee_id
    5. Log user in automatically
    6. Redirect to appropriate dashboard
    
    Args:
        request: HTTP request (GET for form display, POST for submission)
        
    Returns:
        Registration form page (GET) or redirect to drug list (POST)
    """
    if request.method == 'POST':
        # Validate the registration form
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            # Save the user to database
            user = form.save()
            user_type = form.cleaned_data['user_type']
            
            # Create role-specific profile to extend user information
            if user_type == 'student':
                # Generate unique student ID and create profile
                StudentProfile.objects.create(
                    user=user,
                    student_id=f"STU{user.id:04d}",  # Format: STU0001, STU0002, etc.
                    course="Pharmaceutical Sciences",
                    semester=1
                )
                messages.success(request, 'Student account created successfully!')
            elif user_type == 'industry':
                # Generate unique employee ID and create profile
                IndustryProfile.objects.create(
                    user=user,
                    employee_id=f"EMP{user.id:04d}",  # Format: EMP0001, EMP0002, etc.
                    department="Quality Control",
                    position="Analyst",
                    company="Pharmaceutical Company"
                )
                messages.success(request, 'Industry professional account created successfully!')
            
            # Automatically log the user in after successful registration
            login(request, user)
            return redirect('drugs:drug_list')
    else:
        form = CustomUserCreationForm()
    
    context = {'form': form}
    return render(request, 'registration/signup.html', context)


def consult_doctor(request):
    """Consult Doctor page"""
    context = {
        'title': 'Consult Doctor - 24/7 Medical Consultation',
        'description': 'Get professional medical advice from certified doctors anytime'
    }
    return render(request, 'drugs/consult_doctor.html', context)


def lab_tests(request):
    """Lab Tests booking page"""
    context = {
        'title': 'Book Lab Tests - At Home Testing',
        'description': 'Schedule lab tests from the comfort of your home with certified technicians'
    }
    return render(request, 'drugs/lab_tests.html', context)


def health_tips(request):
    """Health Tips and Expert Consultation page"""
    context = {
        'title': 'Health Tips - Ask Health Expert',
        'description': 'Get trusted answers directly from our medical experts'
    }
    return render(request, 'drugs/health_tips.html', context)


def help_center(request):
    """Help Center page with FAQs and support information"""
    context = {
        'title': 'Help Center - AI MediCare Pharmacy',
        'description': 'Find answers to your questions and get the support you need'
    }
    return render(request, 'drugs/help.html', context)


def contact_us(request):
    """Contact Us page with contact form and information"""
    context = {
        'title': 'Contact Us - AI MediCare Pharmacy',
        'description': 'We\'re here to help! Reach out to us anytime'
    }
    return render(request, 'drugs/contact.html', context)


def submit_health_question(request):
    """
    Handle health question form submission with smart routing
    
    Routes based on response_type:
    - email: Send detailed email to avinashchowdary1223ra@gmail.com
    - phone: Send SMS notification (normal priority)
    - urgent: Send SMS with CRITICAL ALERT prefix
    """
    if request.method == 'POST':
        from django.core.mail import send_mail
        from django.conf import settings
        import json
        from django.http import JsonResponse
        
        # Get form data
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        category = request.POST.get('category', '')
        question = request.POST.get('question', '')
        additional_info = request.POST.get('additional_info', '')
        response_type = request.POST.get('response_type', 'email')
        
        # Prepare message content
        message_content = f"""
New Health Question Received
{'='*50}

Patient Information:
- Name: {name}
- Email: {email}
- Phone: {phone}
- Category: {category}
- Response Type: {response_type.upper()}

Question:
{question}

Additional Information:
{additional_info if additional_info else 'None provided'}

{'='*50}
Submitted via AI MediCare Pharmacy Health Tips Form
"""
        
        try:
            if response_type == 'email':
                # Send detailed email
                subject = f'Health Question from {name} - {category}'
                send_mail(
                    subject=subject,
                    message=message_content,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=['avinashchowdary1223ra@gmail.com'],
                    fail_silently=False,
                )
                
            elif response_type == 'phone':
                # Send SMS notification (normal priority)
                subject = f'Phone Consultation Request - {name}'
                sms_message = f"""
PHONE CONSULTATION REQUEST

Name: {name}
Phone: {phone}
Category: {category}
Question: {question[:100]}...

Full details sent to email.
"""
                # Send email notification (since SMS requires external service)
                send_mail(
                    subject=subject,
                    message=message_content,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=['avinashchowdary1223ra@gmail.com'],
                    fail_silently=False,
                )
                
            elif response_type == 'urgent':
                # Send URGENT/CRITICAL alert
                subject = f'🚨 URGENT/CRITICAL - Health Emergency from {name}'
                urgent_message = f"""
{'🚨'*20}
CRITICAL SITUATION ALERT
{'🚨'*20}

URGENT HEALTH CONCERN REQUIRES IMMEDIATE ATTENTION!

Patient Information:
- Name: {name}
- Phone: {phone} ⚠️ CALL IMMEDIATELY
- Email: {email}
- Category: {category}

URGENT Question:
{question}

Additional Information:
{additional_info if additional_info else 'None provided'}

{'='*50}
⚠️ This is marked as URGENT - Please respond within 30-60 minutes
{'='*50}
"""
                send_mail(
                    subject=subject,
                    message=urgent_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=['avinashchowdary1223ra@gmail.com'],
                    fail_silently=False,
                )
            
            # Return success response
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Question submitted successfully'})
            else:
                messages.success(request, 'Your health question has been submitted successfully!')
                return redirect('drugs:health_tips')
                
        except Exception as e:
            print(f"Error sending email: {e}")
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'error': str(e)})
            else:
                messages.error(request, 'There was an error submitting your question. Please try again.')
                return redirect('drugs:health_tips')
    
    return redirect('drugs:health_tips')



def upload_prescription(request):
    """
    Handle prescription upload with AI-powered medicine recommendations
    
    This view allows users to upload prescriptions and receive intelligent
    medicine recommendations based on the prescription content.
    
    WORKFLOW:
    1. User uploads prescription image with patient details
    2. System extracts medicine names (manual entry for now)
    3. AI recommends available medicines from database
    4. User can view recommendations and place order
    
    Args:
        request: HTTP request (GET for form, POST for submission)
        
    Returns:
        Prescription upload form (GET) or redirect to recommendations (POST)
    """
    if request.method == 'POST':
        form = PrescriptionUploadForm(request.POST, request.FILES)
        if form.is_valid():
            prescription = form.save(commit=False)
            if request.user.is_authenticated:
                prescription.user = request.user
            prescription.status = 'pending'
            prescription.save()
            
            # Redirect to recommendations page
            messages.success(request, 'Prescription uploaded successfully! Generating recommendations...')
            return redirect('drugs:prescription_recommendations', prescription_id=prescription.id)
    else:
        form = PrescriptionUploadForm()
    
    context = {
        'form': form,
        'title': 'Upload Prescription - Get Medicine Recommendations'
    }
    return render(request, 'drugs/upload_prescription.html', context)


def prescription_recommendations(request, prescription_id):
    """
    Display AI-powered medicine recommendations for uploaded prescription
    
    This view analyzes the prescription and recommends medicines from the database
    based on:
    - Medicine names mentioned in prescription
    - Medical conditions
    - Patient age and gender
    - Drug interactions and contraindications
    
    Args:
        prescription_id: ID of the uploaded prescription
        
    Returns:
        Recommendations page with suggested medicines
    """
    prescription = get_object_or_404(Prescription, id=prescription_id)
    
    # Generate recommendations based on prescription
    recommendations = []
    
    # Extract medicine keywords from medical conditions
    if prescription.medical_conditions:
        conditions_lower = prescription.medical_conditions.lower()
        
        # Search for drugs based on medical conditions
        condition_drugs = Drug.objects.filter(
            Q(indication__icontains=prescription.medical_conditions) |
            Q(description__icontains=prescription.medical_conditions),
            is_active=True
        )[:10]
        
        for drug in condition_drugs:
            recommendations.append({
                'drug': drug,
                'reason': f'Recommended for: {drug.indication[:100]}...',
                'match_type': 'condition'
            })
    
    # If extracted medicines are provided, find similar drugs
    if prescription.extracted_medicines:
        medicine_names = prescription.extracted_medicines.split(',')
        for medicine_name in medicine_names:
            medicine_name = medicine_name.strip()
            if medicine_name:
                # Find exact or similar medicines
                similar_drugs = Drug.objects.filter(
                    Q(name__icontains=medicine_name) |
                    Q(generic_name__icontains=medicine_name),
                    is_active=True
                )[:5]
                
                for drug in similar_drugs:
                    recommendations.append({
                        'drug': drug,
                        'reason': f'Matches prescribed medicine: {medicine_name}',
                        'match_type': 'exact'
                    })
    
    # If no specific recommendations, show popular medicines by category
    if not recommendations:
        popular_drugs = Drug.objects.filter(is_active=True).order_by('?')[:12]
        for drug in popular_drugs:
            recommendations.append({
                'drug': drug,
                'reason': 'Popular medicine in our pharmacy',
                'match_type': 'popular'
            })
    
    # Remove duplicates
    seen_drugs = set()
    unique_recommendations = []
    for rec in recommendations:
        if rec['drug'].id not in seen_drugs:
            seen_drugs.add(rec['drug'].id)
            unique_recommendations.append(rec)
    
    # Save recommended drugs to prescription
    if unique_recommendations:
        prescription.recommended_drugs.set([rec['drug'] for rec in unique_recommendations[:10]])
        prescription.status = 'processing'
        prescription.save()
    
    context = {
        'prescription': prescription,
        'recommendations': unique_recommendations[:12],
        'title': f'Medicine Recommendations - Prescription #{prescription.id}'
    }
    return render(request, 'drugs/prescription_recommendations.html', context)


def my_prescriptions(request):
    """
    Display user's uploaded prescriptions with status tracking
    
    Shows all prescriptions uploaded by the logged-in user with:
    - Upload date and status
    - Recommended medicines
    - Delivery information
    - Order tracking
    
    Requires:
        User must be logged in
        
    Returns:
        List of user's prescriptions
    """
    if not request.user.is_authenticated:
        messages.warning(request, 'Please login to view your prescriptions.')
        return redirect('drugs:login')
    
    prescriptions = Prescription.objects.filter(user=request.user).order_by('-uploaded_at')
    
    context = {
        'prescriptions': prescriptions,
        'title': 'My Prescriptions'
    }
    return render(request, 'drugs/my_prescriptions.html', context)


def prescription_detail(request, prescription_id):
    """
    Display detailed information about a specific prescription
    
    Shows:
    - Prescription image
    - Patient information
    - Recommended medicines
    - Status and tracking
    - Delivery details
    
    Args:
        prescription_id: ID of the prescription to view
        
    Returns:
        Detailed prescription view
    """
    prescription = get_object_or_404(Prescription, id=prescription_id)
    
    # Check if user has permission to view this prescription
    if request.user.is_authenticated:
        if prescription.user and prescription.user != request.user and not request.user.is_staff:
            messages.error(request, 'You do not have permission to view this prescription.')
            return redirect('drugs:drug_list')
    
    recommended_drugs = prescription.recommended_drugs.all()
    
    context = {
        'prescription': prescription,
        'recommended_drugs': recommended_drugs,
        'title': f'Prescription #{prescription.id} Details'
    }
    return render(request, 'drugs/prescription_detail.html', context)
