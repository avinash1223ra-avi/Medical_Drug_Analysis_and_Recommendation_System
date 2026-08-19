# AI MediCare Pharmacy - Complete URL Reference

## Updated: March 12, 2026

All URLs now follow a consistent structure with proper prefixes.

---

## 🏠 Main Application URLs

### Homepage
- **URL:** http://127.0.0.1:8000/
- **Redirects to:** http://127.0.0.1:8000/drugs/
- **Description:** Main landing page with welcome animation

---

## 💊 Drug Management URLs

### Drug List (Browse All Medicines)
- **URL:** http://127.0.0.1:8000/drugs/
- **Description:** View all available medicines with search and filters

### Drug Search
- **URL:** http://127.0.0.1:8000/drugs/search/
- **Description:** Advanced search with category filters and sorting

### Drug Analysis System ⭐
- **URL:** http://127.0.0.1:8000/drugs/analysis-system/
- **Description:** AI-powered drug analysis with 3 analysis types:
  - Ingredient Analysis
  - Therapeutic Analysis
  - Substitute Analysis

### Drug Detail
- **URL:** http://127.0.0.1:8000/drugs/drug/{drug_id}/
- **Example:** http://127.0.0.1:8000/drugs/drug/1/
- **Description:** Detailed information about a specific drug

### Drugs by Category
- **URL:** http://127.0.0.1:8000/drugs/category/{category_id}/
- **Example:** http://127.0.0.1:8000/drugs/category/1/
- **Description:** View all drugs in a specific category

---

## 🔬 Drug Analysis URLs

### Add Drug Analysis
- **URL:** http://127.0.0.1:8000/drugs/analysis/{drug_id}/
- **Description:** Add laboratory analysis results for a drug
- **Requires:** Login

### View Analysis Results
- **URL:** http://127.0.0.1:8000/drugs/analysis/view/{analysis_id}/
- **Description:** View detailed analysis results

---

## ➕ Drug CRUD Operations

### Add New Drug
- **URL:** http://127.0.0.1:8000/drugs/add/
- **Description:** Add a new drug to the database
- **Requires:** Login

### Edit Drug
- **URL:** http://127.0.0.1:8000/drugs/edit/{drug_id}/
- **Description:** Edit existing drug information
- **Requires:** Login + Permission

### Delete Drug
- **URL:** http://127.0.0.1:8000/drugs/delete/{drug_id}/
- **Description:** Soft delete a drug (mark as inactive)
- **Requires:** Login + Permission

---

## 🏥 Health Services URLs

### Consult Doctor
- **URL:** http://127.0.0.1:8000/drugs/consult-doctor/
- **Description:** 24/7 medical consultation booking

### Lab Tests
- **URL:** http://127.0.0.1:8000/drugs/lab-tests/
- **Description:** Book lab tests at home

### Health Tips (Ask Health Expert)
- **URL:** http://127.0.0.1:8000/drugs/health-tips/
- **Description:** Submit health questions to medical experts

### Submit Health Question
- **URL:** http://127.0.0.1:8000/drugs/submit-health-question/
- **Method:** POST
- **Description:** Form submission endpoint for health questions

---

## 📞 Support URLs

### Help Center
- **URL:** http://127.0.0.1:8000/drugs/help/
- **Description:** FAQs and support information

### Contact Us
- **URL:** http://127.0.0.1:8000/drugs/contact/
- **Description:** Contact form and information

---

## 👤 Authentication URLs

### Login
- **URL:** http://127.0.0.1:8000/drugs/login/
- **Description:** User login page

### Logout
- **URL:** http://127.0.0.1:8000/drugs/logout/
- **Description:** User logout

### Sign Up
- **URL:** http://127.0.0.1:8000/drugs/signup/
- **Description:** New user registration (Student/Industry)

---

## 🎓 Student Portal URLs

### Student Dashboard
- **URL:** http://127.0.0.1:8000/students/dashboard/
- **Description:** Student dashboard with overview

### Student Profile
- **URL:** http://127.0.0.1:8000/students/profile/
- **Description:** View student profile

### Edit Student Profile
- **URL:** http://127.0.0.1:8000/students/edit-profile/
- **Description:** Edit student information

---

## 🏭 Industry Portal URLs

### Industry Dashboard
- **URL:** http://127.0.0.1:8000/industry/dashboard/
- **Description:** Industry professional dashboard

### Edit Industry Profile
- **URL:** http://127.0.0.1:8000/industry/edit-profile/
- **Description:** Edit industry professional information

---

## 📚 Training/Education URLs

### Training Modules
- **URL:** http://127.0.0.1:8000/training/modules/
- **Description:** Browse all health education modules

### Module Detail
- **URL:** http://127.0.0.1:8000/training/module/{module_id}/
- **Description:** View module lessons and quizzes

### Lesson Detail
- **URL:** http://127.0.0.1:8000/training/lesson/{lesson_id}/
- **Description:** View lesson content

### Take Quiz
- **URL:** http://127.0.0.1:8000/training/quiz/{quiz_id}/
- **Description:** Take a module quiz (10 questions)

### Quiz Results
- **URL:** http://127.0.0.1:8000/training/quiz/{quiz_id}/results/
- **Description:** View quiz results with feedback

### Learning Progress
- **URL:** http://127.0.0.1:8000/training/progress/
- **Description:** Track learning progress with dynamic animations

### Certificates
- **URL:** http://127.0.0.1:8000/training/certificates/
- **Description:** View earned certificates

---

## 🛡️ Admin Panel URLs

### Admin Login
- **URL:** http://127.0.0.1:8000/admin-panel/login/
- **Credentials:** admin / admin123
- **Description:** Custom admin panel login

### Admin Dashboard
- **URL:** http://127.0.0.1:8000/admin-panel/dashboard/
- **Description:** Admin dashboard with statistics

### Manage Drugs
- **URL:** http://127.0.0.1:8000/admin-panel/drugs/
- **Description:** View and manage all drugs

### Manage Categories
- **URL:** http://127.0.0.1:8000/admin-panel/categories/
- **Description:** Manage drug categories

### Manage Analyses
- **URL:** http://127.0.0.1:8000/admin-panel/analyses/
- **Description:** View all drug analyses

### Admin Profile
- **URL:** http://127.0.0.1:8000/admin-panel/profile/
- **Description:** Admin profile settings

### Admin Settings
- **URL:** http://127.0.0.1:8000/admin-panel/settings/
- **Description:** System settings

---

## 🔧 Django Admin URLs

### Django Admin Panel
- **URL:** http://127.0.0.1:8000/admin/
- **Credentials:** admin / admin123
- **Description:** Built-in Django administration

---

## 📊 Quick Access Summary

### Most Used URLs:
1. **Homepage:** http://127.0.0.1:8000/
2. **Drug Analysis:** http://127.0.0.1:8000/drugs/analysis-system/
3. **Browse Medicines:** http://127.0.0.1:8000/drugs/search/
4. **Training Modules:** http://127.0.0.1:8000/training/modules/
5. **Admin Panel:** http://127.0.0.1:8000/admin-panel/login/

---

## 🔍 URL Pattern Structure

```
Root Level:
├── / → Redirects to /drugs/
├── /admin/ → Django Admin
├── /admin-panel/ → Custom Admin Panel
├── /drugs/ → Drug Management
├── /students/ → Student Portal
├── /industry/ → Industry Portal
└── /training/ → Health Education

Drug URLs (/drugs/):
├── / → Drug List
├── /search/ → Drug Search
├── /analysis-system/ → Drug Analysis ⭐
├── /drug/{id}/ → Drug Detail
├── /category/{id}/ → Category Drugs
├── /add/ → Add Drug
├── /edit/{id}/ → Edit Drug
├── /delete/{id}/ → Delete Drug
├── /analysis/{id}/ → Add Analysis
├── /analysis/view/{id}/ → View Analysis
├── /consult-doctor/ → Consult Doctor
├── /lab-tests/ → Lab Tests
├── /health-tips/ → Health Tips
├── /help/ → Help Center
├── /contact/ → Contact Us
├── /login/ → Login
├── /logout/ → Logout
└── /signup/ → Sign Up
```

---

## 🎯 Testing URLs

### Test Drug Analysis:
```
Ingredient Analysis:
http://127.0.0.1:8000/drugs/analysis-system/?search=Paracetamol&type=ingredient

Therapeutic Analysis:
http://127.0.0.1:8000/drugs/analysis-system/?search=diabetes&type=therapeutic

Substitute Analysis:
http://127.0.0.1:8000/drugs/analysis-system/?search=Metformin&type=substitute
```

---

## ✅ URL Changes Summary

### Before:
- ❌ http://127.0.0.1:8000/analysis-system/ (404 Error)
- ❌ Inconsistent URL structure

### After:
- ✅ http://127.0.0.1:8000/drugs/analysis-system/ (Working)
- ✅ Consistent `/drugs/` prefix for all drug-related URLs
- ✅ Root URL redirects to `/drugs/`
- ✅ All navbar links updated automatically

---

## 📝 Notes

1. All drug-related URLs now have the `/drugs/` prefix
2. Root URL (/) automatically redirects to /drugs/
3. URL patterns are consistent across the application
4. Django URL reverse ({% url %}) handles all links automatically
5. No manual link updates needed in templates

---

## 🚀 Server Information

- **Server:** http://127.0.0.1:8000/
- **Status:** Running
- **Django Version:** 4.2.7
- **Debug Mode:** True
- **Database:** SQLite (db.sqlite3)
- **Total Drugs:** 42
- **Total Categories:** 20

---

## 🔐 Credentials

### Admin Panel:
- Username: admin
- Password: admin123

### Django Admin:
- Username: admin
- Password: admin123

---

**Last Updated:** March 12, 2026
**Status:** ✅ All URLs Working Correctly
