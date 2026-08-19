"""
Drug Analyzer System - Training Views Module

This module handles training and assessment functionality:
    - Training module listing and browsing
    - Module detail and lesson display
    - Progress tracking through modules
    - Quiz taking and automated grading
    - Score calculation and feedback
    - Certificate generation for completed modules
    - Overall progress analytics

All views include proper authentication, progress tracking,
and user feedback through Django messages.

Author: [Your Name]
Date: 2024
License: Educational Purpose
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Avg, Q, Max
from django.utils import timezone
from .models import (
    TrainingModule, Lesson, TrainingProgress, Quiz, QuizQuestion, 
    QuizOption, QuizAttempt, QuizAnswer
)
from .forms import QuizAttemptForm


@login_required
def training_modules(request):
    """Display all available training modules"""
    modules = TrainingModule.objects.filter(is_active=True)
    
    # Filter by type
    module_type = request.GET.get('type')
    if module_type:
        modules = modules.filter(module_type=module_type)
    
    # Filter by difficulty
    difficulty = request.GET.get('difficulty')
    if difficulty:
        modules = modules.filter(difficulty_level=difficulty)
    
    # Get user's progress for each module
    user_progress = []
    if request.user.is_authenticated:
        progress_records = TrainingProgress.objects.filter(user=request.user)
        for progress in progress_records:
            user_progress.append(progress)
    
    context = {
        'modules': modules,
        'module_type': module_type,
        'difficulty': difficulty,
        'user_progress': user_progress,
    }
    return render(request, 'training/modules.html', context)


@login_required
def module_detail(request, module_id):
    """Display detailed information about a training module"""
    module = get_object_or_404(TrainingModule, id=module_id, is_active=True)
    lessons = module.lessons.all()
    quizzes = module.quizzes.filter(is_active=True)
    
    # Get user's progress
    try:
        progress = TrainingProgress.objects.get(user=request.user, module=module)
    except TrainingProgress.DoesNotExist:
        progress = None
    
    context = {
        'module': module,
        'lessons': lessons,
        'quizzes': quizzes,
        'progress': progress,
    }
    return render(request, 'training/module_detail.html', context)


@login_required
def start_module(request, module_id):
    """Start a training module"""
    module = get_object_or_404(TrainingModule, id=module_id, is_active=True)
    
    # Create or get progress record
    progress, created = TrainingProgress.objects.get_or_create(
        user=request.user,
        module=module
    )
    
    if created:
        messages.success(request, f'Started training module: {module.title}')
    else:
        messages.info(request, f'Resumed training module: {module.title}')
    
    return redirect('training:module_detail', module_id=module.id)


@login_required
def lesson_detail(request, lesson_id):
    """Display lesson content"""
    lesson = get_object_or_404(Lesson, id=lesson_id)
    
    # Check if user has access to this lesson
    try:
        progress = TrainingProgress.objects.get(user=request.user, module=lesson.module)
    except TrainingProgress.DoesNotExist:
        messages.error(request, 'You must start the module first.')
        return redirect('training:module_detail', module_id=lesson.module.id)
    
    # Update current lesson
    progress.current_lesson = lesson
    progress.save()
    
    context = {
        'lesson': lesson,
        'progress': progress,
    }
    return render(request, 'training/lesson_detail.html', context)


@login_required
def complete_lesson(request, lesson_id):
    """Mark lesson as completed"""
    lesson = get_object_or_404(Lesson, id=lesson_id)
    
    try:
        progress = TrainingProgress.objects.get(user=request.user, module=lesson.module)
    except TrainingProgress.DoesNotExist:
        messages.error(request, 'You must start the module first.')
        return redirect('training:module_detail', module_id=lesson.module.id)
    
    # Calculate progress percentage
    total_lessons = lesson.module.lessons.count()
    completed_lessons = progress.current_lesson.order if progress.current_lesson else 0
    
    if lesson.order > completed_lessons:
        progress.current_lesson = lesson
        progress_percentage = (lesson.order / total_lessons) * 100
        progress.progress_percentage = progress_percentage
        
        # Check if module is completed
        if lesson.order == total_lessons:
            progress.is_completed = True
            progress.completed_at = timezone.now()
            messages.success(request, f'Congratulations! You completed the module: {lesson.module.title}')
        else:
            messages.success(request, f'Lesson completed: {lesson.title}')
        
        progress.save()
    
    return redirect('training:module_detail', module_id=lesson.module.id)


@login_required
def take_quiz(request, quiz_id):
    """Take a quiz"""
    quiz = get_object_or_404(Quiz, id=quiz_id, is_active=True)
    
    # Check if user has access to this quiz
    try:
        progress = TrainingProgress.objects.get(user=request.user, module=quiz.module)
    except TrainingProgress.DoesNotExist:
        messages.error(request, 'You must start the module first.')
        return redirect('training:module_detail', module_id=quiz.module.id)
    
    # Check attempt limit
    attempts = QuizAttempt.objects.filter(user=request.user, quiz=quiz)
    if attempts.count() >= quiz.max_attempts:
        messages.error(request, f'You have reached the maximum number of attempts ({quiz.max_attempts}) for this quiz.')
        return redirect('training:module_detail', module_id=quiz.module.id)
    
    # Create new attempt
    attempt = QuizAttempt.objects.create(
        user=request.user,
        quiz=quiz,
        attempt_number=attempts.count() + 1
    )
    
    questions = quiz.questions.all()
    
    context = {
        'quiz': quiz,
        'attempt': attempt,
        'questions': questions,
    }
    return render(request, 'training/take_quiz.html', context)


@login_required
def submit_quiz(request, quiz_id):
    """Submit quiz answers"""
    quiz = get_object_or_404(Quiz, id=quiz_id, is_active=True)
    
    if request.method != 'POST':
        return redirect('training:take_quiz', quiz_id=quiz.id)
    
    # Get the latest attempt
    try:
        attempt = QuizAttempt.objects.filter(user=request.user, quiz=quiz).latest('started_at')
    except QuizAttempt.DoesNotExist:
        messages.error(request, 'No quiz attempt found.')
        return redirect('training:take_quiz', quiz_id=quiz.id)
    
    if attempt.completed_at:
        messages.error(request, 'This quiz has already been submitted.')
        return redirect('training:module_detail', module_id=quiz.module.id)
    
    # Process answers
    total_points = 0
    earned_points = 0
    
    for question in quiz.questions.all():
        total_points += question.points
        
        if question.question_type == 'multiple_choice':
            selected_option_id = request.POST.get(f'question_{question.id}')
            if selected_option_id:
                try:
                    selected_option = QuizOption.objects.get(id=selected_option_id, question=question)
                    QuizAnswer.objects.create(
                        attempt=attempt,
                        question=question,
                        selected_option=selected_option,
                        is_correct=selected_option.is_correct,
                        points_earned=question.points if selected_option.is_correct else 0
                    )
                    if selected_option.is_correct:
                        earned_points += question.points
                except QuizOption.DoesNotExist:
                    pass
        
        elif question.question_type == 'true_false':
            answer = request.POST.get(f'question_{question.id}')
            if answer:
                correct_option = question.options.filter(is_correct=True).first()
                is_correct = (answer == 'true' and correct_option.option_text.lower() == 'true') or \
                           (answer == 'false' and correct_option.option_text.lower() == 'false')
                
                QuizAnswer.objects.create(
                    attempt=attempt,
                    question=question,
                    text_answer=answer,
                    is_correct=is_correct,
                    points_earned=question.points if is_correct else 0
                )
                if is_correct:
                    earned_points += question.points
        
        elif question.question_type == 'short_answer':
            answer = request.POST.get(f'question_{question.id}', '').strip()
            if answer:
                # Simple keyword matching for short answers
                correct_keywords = question.options.filter(is_correct=True).values_list('option_text', flat=True)
                is_correct = any(keyword.lower() in answer.lower() for keyword in correct_keywords)
                
                QuizAnswer.objects.create(
                    attempt=attempt,
                    question=question,
                    text_answer=answer,
                    is_correct=is_correct,
                    points_earned=question.points if is_correct else 0
                )
                if is_correct:
                    earned_points += question.points
    
    # Calculate score
    score = (earned_points / total_points * 100) if total_points > 0 else 0
    attempt.score = score
    attempt.is_passed = score >= quiz.passing_score
    attempt.completed_at = timezone.now()
    attempt.save()
    
    if attempt.is_passed:
        messages.success(request, f'Quiz passed! Score: {score:.1f}%')
    else:
        messages.warning(request, f'Quiz not passed. Score: {score:.1f}% (Required: {quiz.passing_score}%)')
    
    return redirect('training:quiz_results', attempt_id=attempt.id)


@login_required
def training_progress(request):
    """Display user's training progress"""
    progress_records = TrainingProgress.objects.filter(user=request.user).select_related('module')
    
    # Calculate overall statistics
    total_modules = TrainingModule.objects.filter(is_active=True).count()
    completed_modules = progress_records.filter(is_completed=True).count()
    in_progress_modules = progress_records.filter(is_completed=False).count()
    
    # Get quiz statistics
    quiz_attempts = QuizAttempt.objects.filter(user=request.user)
    total_quizzes = quiz_attempts.count()
    passed_quizzes = quiz_attempts.filter(is_passed=True).count()
    avg_score = quiz_attempts.aggregate(avg_score=Avg('score'))['avg_score'] or 0
    
    context = {
        'progress_records': progress_records,
        'total_modules': total_modules,
        'completed_modules': completed_modules,
        'in_progress_modules': in_progress_modules,
        'total_quizzes': total_quizzes,
        'passed_quizzes': passed_quizzes,
        'avg_score': round(avg_score, 1),
    }
    return render(request, 'training/progress.html', context)


@login_required
def certificates(request):
    """Display user's certificates (completed modules)"""
    completed_modules = TrainingProgress.objects.filter(
        user=request.user, 
        is_completed=True
    ).select_related('module')
    
    context = {
        'completed_modules': completed_modules,
    }
    return render(request, 'training/certificates.html', context)


@login_required
def quiz_results(request, attempt_id):
    """Display quiz results after submission"""
    attempt = get_object_or_404(QuizAttempt, id=attempt_id, user=request.user)
    
    # Get all answers with questions and correct options
    answers = attempt.answers.select_related('question', 'selected_option').all()
    
    # Calculate statistics
    total_questions = attempt.quiz.questions.count()
    correct_answers = answers.filter(is_correct=True).count()
    incorrect_answers = total_questions - correct_answers
    
    # Get correct options for each question
    results = []
    for answer in answers:
        correct_option = answer.question.options.filter(is_correct=True).first()
        results.append({
            'question': answer.question,
            'user_answer': answer.selected_option or answer.text_answer,
            'correct_answer': correct_option,
            'is_correct': answer.is_correct,
            'points_earned': answer.points_earned,
        })
    
    context = {
        'attempt': attempt,
        'results': results,
        'total_questions': total_questions,
        'correct_answers': correct_answers,
        'incorrect_answers': incorrect_answers,
    }
    return render(request, 'training/quiz_results.html', context)
