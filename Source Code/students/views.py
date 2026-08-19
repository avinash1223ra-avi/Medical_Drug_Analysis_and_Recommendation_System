"""
Drug Analyzer System - Student Views Module

This module handles all student-related views and functionality:
    - Student dashboard with progress overview
    - Profile management (view, edit)
    - Learning progress tracking
    - Personal notes management (create, edit, delete)
    - Quiz taking and results display
    - Progress analytics and statistics

All views require user authentication and provide appropriate
feedback through Django messages framework.

Author: [Your Name]
Date: 2024
License: Educational Purpose
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Avg, Count, Max
from .models import StudentProfile, StudentProgress, StudentQuiz, StudentNote
from .forms import StudentProfileForm, StudentNoteForm
from drugs.models import DrugCategory, Drug


@login_required
def student_dashboard(request):
    """Student dashboard with overview of progress"""
    try:
        profile = request.user.studentprofile
    except StudentProfile.DoesNotExist:
        messages.warning(request, 'Please complete your student profile first.')
        return redirect('students:profile')
    
    # Get student's progress
    progress = StudentProgress.objects.filter(student=request.user)
    
    # Get recent quiz attempts
    recent_quizzes = StudentQuiz.objects.filter(student=request.user)[:5]
    
    # Get recent notes
    recent_notes = StudentNote.objects.filter(student=request.user)[:5]
    
    # Calculate overall statistics
    total_categories = DrugCategory.objects.count()
    completed_categories = progress.filter(completed_lessons__gt=0).count()
    avg_score = StudentQuiz.objects.filter(student=request.user).aggregate(
        avg_score=Avg('score')
    )['avg_score'] or 0
    
    context = {
        'profile': profile,
        'progress': progress,
        'recent_quizzes': recent_quizzes,
        'recent_notes': recent_notes,
        'total_categories': total_categories,
        'completed_categories': completed_categories,
        'avg_score': round(avg_score, 1),
    }
    return render(request, 'students/dashboard.html', context)


@login_required
def student_profile(request):
    """Display student profile"""
    try:
        profile = request.user.studentprofile
    except StudentProfile.DoesNotExist:
        messages.info(request, 'Please create your student profile.')
        return redirect('students:edit_profile')
    
    context = {'profile': profile}
    return render(request, 'students/profile.html', context)


@login_required
def edit_profile(request):
    """Edit student profile"""
    try:
        profile = request.user.studentprofile
    except StudentProfile.DoesNotExist:
        profile = None
    
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, instance=profile)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('students:profile')
    else:
        form = StudentProfileForm(instance=profile)
    
    context = {'form': form, 'profile': profile}
    return render(request, 'students/edit_profile.html', context)


@login_required
def student_progress(request):
    """Display student's learning progress"""
    progress = StudentProgress.objects.filter(student=request.user).select_related('drug_category')
    
    # Calculate overall progress
    total_categories = DrugCategory.objects.count()
    completed_categories = progress.filter(completed_lessons__gt=0).count()
    overall_progress = (completed_categories / total_categories * 100) if total_categories > 0 else 0
    
    context = {
        'progress': progress,
        'total_categories': total_categories,
        'completed_categories': completed_categories,
        'overall_progress': round(overall_progress, 1),
    }
    return render(request, 'students/progress.html', context)


@login_required
def student_notes(request):
    """Display student's personal notes"""
    notes = StudentNote.objects.filter(student=request.user).select_related('drug')
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        notes = notes.filter(
            title__icontains=search_query
        ) | notes.filter(
            content__icontains=search_query
        )
    
    context = {
        'notes': notes,
        'search_query': search_query,
    }
    return render(request, 'students/notes.html', context)


@login_required
def add_note(request, drug_id):
    """Add a new note for a drug"""
    drug = get_object_or_404(Drug, id=drug_id, is_active=True)
    
    if request.method == 'POST':
        form = StudentNoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.student = request.user
            note.drug = drug
            note.save()
            messages.success(request, 'Note added successfully.')
            return redirect('students:notes')
    else:
        form = StudentNoteForm()
    
    context = {'form': form, 'drug': drug}
    return render(request, 'students/add_note.html', context)


@login_required
def edit_note(request, note_id):
    """Edit an existing note"""
    note = get_object_or_404(StudentNote, id=note_id, student=request.user)
    
    if request.method == 'POST':
        form = StudentNoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            messages.success(request, 'Note updated successfully.')
            return redirect('students:notes')
    else:
        form = StudentNoteForm(instance=note)
    
    context = {'form': form, 'note': note}
    return render(request, 'students/edit_note.html', context)


@login_required
def delete_note(request, note_id):
    """Delete a note"""
    note = get_object_or_404(StudentNote, id=note_id, student=request.user)
    
    if request.method == 'POST':
        note.delete()
        messages.success(request, 'Note deleted successfully.')
        return redirect('students:notes')
    
    context = {'note': note}
    return render(request, 'students/delete_note.html', context)


@login_required
def take_quiz(request, category_id):
    """Take a quiz for a specific drug category"""
    category = get_object_or_404(DrugCategory, id=category_id)
    
    # Sample quiz questions (in a real application, these would be stored in the database)
    quiz_questions = [
        {
            'question': f'What is the primary use of drugs in the {category.name} category?',
            'options': ['Treatment', 'Prevention', 'Diagnosis', 'All of the above'],
            'correct': 3
        },
        {
            'question': f'Which of the following is NOT a common side effect of {category.name} drugs?',
            'options': ['Nausea', 'Headache', 'Improved vision', 'Dizziness'],
            'correct': 2
        },
        {
            'question': f'How should {category.name} drugs typically be stored?',
            'options': ['In sunlight', 'At room temperature', 'In freezer', 'In refrigerator'],
            'correct': 1
        }
    ]
    
    if request.method == 'POST':
        # Calculate score
        score = 0
        total_questions = len(quiz_questions)
        
        for i, question in enumerate(quiz_questions):
            user_answer = request.POST.get(f'question_{i}')
            if user_answer and int(user_answer) == question['correct']:
                score += 1
        
        percentage_score = (score / total_questions) * 100
        
        # Save quiz result
        quiz = StudentQuiz.objects.create(
            student=request.user,
            drug_category=category,
            score=percentage_score,
            total_questions=total_questions,
            correct_answers=score,
            time_taken=5  # Placeholder - in real app, calculate actual time
        )
        
        # Update progress
        progress, created = StudentProgress.objects.get_or_create(
            student=request.user,
            drug_category=category
        )
        progress.quiz_score = percentage_score
        progress.save()
        
        messages.success(request, f'Quiz completed! Your score: {percentage_score:.1f}%')
        return redirect('students:quiz_results')
    
    context = {
        'category': category,
        'questions': quiz_questions,
    }
    return render(request, 'students/take_quiz.html', context)


@login_required
def quiz_results(request):
    """Display quiz results"""
    quizzes = StudentQuiz.objects.filter(student=request.user).select_related('drug_category')
    
    # Calculate statistics
    total_quizzes = quizzes.count()
    avg_score = quizzes.aggregate(avg_score=Avg('score'))['avg_score'] or 0
    best_score = quizzes.aggregate(best_score=Max('score'))['best_score'] or 0
    
    context = {
        'quizzes': quizzes,
        'total_quizzes': total_quizzes,
        'avg_score': round(avg_score, 1),
        'best_score': round(best_score, 1),
    }
    return render(request, 'students/quiz_results.html', context)
