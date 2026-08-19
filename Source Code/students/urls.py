from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('', views.student_dashboard, name='dashboard'),
    path('profile/', views.student_profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('progress/', views.student_progress, name='progress'),
    path('notes/', views.student_notes, name='notes'),
    path('notes/add/<int:drug_id>/', views.add_note, name='add_note'),
    path('notes/edit/<int:note_id>/', views.edit_note, name='edit_note'),
    path('notes/delete/<int:note_id>/', views.delete_note, name='delete_note'),
    path('quiz/<int:category_id>/', views.take_quiz, name='take_quiz'),
    path('quiz/results/', views.quiz_results, name='quiz_results'),
]
