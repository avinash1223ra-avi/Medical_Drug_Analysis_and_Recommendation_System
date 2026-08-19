"""
Drug Analyzer System - Student Models Module

This module defines data models for student-related functionality:
    - StudentProfile: Extended profile information for student users
    - StudentProgress: Learning progress tracking by category
    - StudentQuiz: Quiz attempt records and scores
    - StudentNote: Personal notes and study materials

These models enable personalized learning experiences, progress tracking,
and knowledge reinforcement through assessments.

Author: [Your Name]
Date: 2024
License: Educational Purpose
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class StudentProfile(models.Model):
    """Extended profile for students"""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=20, unique=True)
    course = models.CharField(max_length=100)
    semester = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(8)])
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} ({self.student_id})"


class StudentProgress(models.Model):
    """Track student's learning progress"""
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progress')
    drug_category = models.ForeignKey('drugs.DrugCategory', on_delete=models.CASCADE)
    completed_lessons = models.IntegerField(default=0)
    total_lessons = models.IntegerField(default=0)
    quiz_score = models.FloatField(default=0.0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    last_accessed = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['student', 'drug_category']
    
    def __str__(self):
        return f"{self.student.username} - {self.drug_category.name}"


class StudentQuiz(models.Model):
    """Quiz attempts by students"""
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quizzes')
    drug_category = models.ForeignKey('drugs.DrugCategory', on_delete=models.CASCADE)
    score = models.FloatField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    total_questions = models.IntegerField()
    correct_answers = models.IntegerField()
    attempted_at = models.DateTimeField(auto_now_add=True)
    time_taken = models.IntegerField(help_text="Time taken in minutes")
    
    class Meta:
        ordering = ['-attempted_at']
    
    def __str__(self):
        return f"{self.student.username} - {self.drug_category.name} - {self.score}%"


class StudentNote(models.Model):
    """Personal notes made by students"""
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    drug = models.ForeignKey('drugs.Drug', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"{self.student.username} - {self.title}"
