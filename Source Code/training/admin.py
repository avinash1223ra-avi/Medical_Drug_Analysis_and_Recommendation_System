from django.contrib import admin
from .models import (
    TrainingModule, Lesson, TrainingProgress, Quiz, QuizQuestion, 
    QuizOption, QuizAttempt, QuizAnswer
)


@admin.register(TrainingModule)
class TrainingModuleAdmin(admin.ModelAdmin):
    list_display = ['title', 'module_type', 'difficulty_level', 'estimated_duration', 'is_active', 'created_at']
    list_filter = ['module_type', 'difficulty_level', 'is_active', 'created_at']
    search_fields = ['title', 'description', 'learning_objectives']
    readonly_fields = ['created_at']


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['title', 'module', 'lesson_type', 'order', 'duration_minutes']
    list_filter = ['lesson_type', 'module']
    search_fields = ['title', 'content']
    ordering = ['module', 'order']


@admin.register(TrainingProgress)
class TrainingProgressAdmin(admin.ModelAdmin):
    list_display = ['user', 'module', 'progress_percentage', 'is_completed', 'started_at']
    list_filter = ['is_completed', 'started_at', 'module']
    search_fields = ['user__username', 'module__title']
    readonly_fields = ['started_at']


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'module', 'time_limit_minutes', 'passing_score', 'is_active']
    list_filter = ['is_active', 'module']
    search_fields = ['title', 'description']


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ['question_text', 'quiz', 'question_type', 'order', 'points']
    list_filter = ['question_type', 'quiz']
    search_fields = ['question_text']
    ordering = ['quiz', 'order']


@admin.register(QuizOption)
class QuizOptionAdmin(admin.ModelAdmin):
    list_display = ['option_text', 'question', 'is_correct', 'order']
    list_filter = ['is_correct']
    search_fields = ['option_text']
    ordering = ['question', 'order']


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'quiz', 'score', 'is_passed', 'attempt_number', 'started_at']
    list_filter = ['is_passed', 'started_at', 'quiz']
    search_fields = ['user__username', 'quiz__title']
    readonly_fields = ['started_at']


@admin.register(QuizAnswer)
class QuizAnswerAdmin(admin.ModelAdmin):
    list_display = ['attempt', 'question', 'is_correct', 'points_earned']
    list_filter = ['is_correct']
    search_fields = ['attempt__user__username', 'question__question_text']
