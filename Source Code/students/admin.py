from django.contrib import admin
from .models import StudentProfile, StudentProgress, StudentQuiz, StudentNote


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'student_id', 'course', 'semester', 'created_at']
    list_filter = ['course', 'semester', 'created_at']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'student_id']
    readonly_fields = ['created_at']


@admin.register(StudentProgress)
class StudentProgressAdmin(admin.ModelAdmin):
    list_display = ['student', 'drug_category', 'completed_lessons', 'total_lessons', 'quiz_score', 'last_accessed']
    list_filter = ['drug_category', 'last_accessed']
    search_fields = ['student__username', 'drug_category__name']
    readonly_fields = ['last_accessed']


@admin.register(StudentQuiz)
class StudentQuizAdmin(admin.ModelAdmin):
    list_display = ['student', 'drug_category', 'score', 'correct_answers', 'total_questions', 'attempted_at']
    list_filter = ['drug_category', 'attempted_at']
    search_fields = ['student__username', 'drug_category__name']
    readonly_fields = ['attempted_at']


@admin.register(StudentNote)
class StudentNoteAdmin(admin.ModelAdmin):
    list_display = ['student', 'drug', 'title', 'created_at', 'updated_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['student__username', 'drug__name', 'title']
    readonly_fields = ['created_at', 'updated_at']
