"""
Drug Analyzer System - Training Models Module

This module defines the training and assessment system:
    - TrainingModule: Educational modules with different difficulty levels
    - Lesson: Individual lessons within modules
    - TrainingProgress: User progress tracking through modules
    - Quiz: Assessment quizzes with multiple question types
    - QuizQuestion: Questions with multiple choice, true/false, short answer
    - QuizOption: Answer choices for multiple choice questions
    - QuizAttempt: User quiz attempts with scoring
    - QuizAnswer: Individual question answers

The training system provides structured learning paths with assessments,
progress tracking, and certificate generation upon completion.

Author: [Your Name]
Date: 2024
License: Educational Purpose
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class TrainingModule(models.Model):
    """Training modules for drug education"""
    MODULE_TYPES = [
        ('basic', 'Basic Drug Knowledge'),
        ('advanced', 'Advanced Pharmacology'),
        ('safety', 'Drug Safety'),
        ('regulatory', 'Regulatory Compliance'),
        ('analysis', 'Drug Analysis'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    module_type = models.CharField(max_length=20, choices=MODULE_TYPES)
    difficulty_level = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Difficulty level from 1 (beginner) to 5 (expert)"
    )
    estimated_duration = models.IntegerField(help_text="Duration in minutes")
    prerequisites = models.TextField(blank=True, help_text="Required prior knowledge")
    learning_objectives = models.TextField(help_text="What students will learn")
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['difficulty_level', 'title']
    
    def __str__(self):
        return f"{self.title} ({self.get_module_type_display()})"


class Lesson(models.Model):
    """Individual lessons within training modules"""
    module = models.ForeignKey(TrainingModule, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    content = models.TextField()
    order = models.IntegerField(help_text="Order within the module")
    lesson_type = models.CharField(max_length=20, choices=[
        ('theory', 'Theory'),
        ('practical', 'Practical'),
        ('case_study', 'Case Study'),
        ('quiz', 'Quiz'),
    ])
    duration_minutes = models.IntegerField(default=30)
    resources = models.TextField(blank=True, help_text="Additional resources and references")
    
    class Meta:
        ordering = ['module', 'order']
        unique_together = ['module', 'order']
    
    def __str__(self):
        return f"{self.module.title} - {self.title}"


class TrainingProgress(models.Model):
    """Track user progress through training modules"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='training_progress')
    module = models.ForeignKey(TrainingModule, on_delete=models.CASCADE)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    current_lesson = models.ForeignKey(Lesson, on_delete=models.SET_NULL, null=True, blank=True)
    progress_percentage = models.FloatField(default=0.0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    is_completed = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ['user', 'module']
    
    def __str__(self):
        return f"{self.user.username} - {self.module.title}"


class Quiz(models.Model):
    """Quizzes for training modules"""
    module = models.ForeignKey(TrainingModule, on_delete=models.CASCADE, related_name='quizzes')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    time_limit_minutes = models.IntegerField(default=30)
    passing_score = models.FloatField(default=70.0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    max_attempts = models.IntegerField(default=3)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['module', 'title']
    
    def __str__(self):
        return f"{self.module.title} - {self.title}"


class QuizQuestion(models.Model):
    """Questions for quizzes"""
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    question_text = models.TextField()
    question_type = models.CharField(max_length=20, choices=[
        ('multiple_choice', 'Multiple Choice'),
        ('true_false', 'True/False'),
        ('short_answer', 'Short Answer'),
    ])
    order = models.IntegerField()
    points = models.IntegerField(default=1)
    
    class Meta:
        ordering = ['quiz', 'order']
        unique_together = ['quiz', 'order']
    
    def __str__(self):
        return f"{self.quiz.title} - Question {self.order}"


class QuizOption(models.Model):
    """Answer options for quiz questions"""
    question = models.ForeignKey(QuizQuestion, on_delete=models.CASCADE, related_name='options')
    option_text = models.CharField(max_length=500)
    is_correct = models.BooleanField(default=False)
    order = models.IntegerField()
    
    class Meta:
        ordering = ['question', 'order']
    
    def __str__(self):
        return f"{self.question} - Option {self.order}"


class QuizAttempt(models.Model):
    """User attempts at quizzes"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quiz_attempts')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    score = models.FloatField(null=True, blank=True)
    is_passed = models.BooleanField(default=False)
    attempt_number = models.IntegerField(default=1)
    
    class Meta:
        ordering = ['-started_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.quiz.title} - Attempt {self.attempt_number}"


class QuizAnswer(models.Model):
    """User answers to quiz questions"""
    attempt = models.ForeignKey(QuizAttempt, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(QuizQuestion, on_delete=models.CASCADE)
    selected_option = models.ForeignKey(QuizOption, on_delete=models.CASCADE, null=True, blank=True)
    text_answer = models.TextField(blank=True)
    is_correct = models.BooleanField(default=False)
    points_earned = models.FloatField(default=0.0)
    
    class Meta:
        unique_together = ['attempt', 'question']
    
    def __str__(self):
        return f"{self.attempt} - {self.question}"
