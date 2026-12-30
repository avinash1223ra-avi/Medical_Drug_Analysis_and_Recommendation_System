# Drug Analyzer System - Comprehensive Web Application

## 📋 Project Overview

The **Drug Analyzer System** is a sophisticated Django-based web application designed for pharmaceutical education, quality control, and drug information management. This system provides a comprehensive platform for students, industry professionals, and educators to access, analyze, and manage pharmaceutical data.

## 🎯 Purpose & Objective

This project serves as an educational tool that bridges the gap between theoretical knowledge and practical pharmaceutical applications. It enables:

- **Students**: Learn about drug composition, interactions, and regulatory compliance
- **Industry Professionals**: Track quality control, manufacturing records, and regulatory compliance
- **Educators**: Provide structured training modules with assessment capabilities

## 🌟 Key Features

### 1. Drug Information Management
- Comprehensive drug database with detailed information
- Search and filter drugs by category, manufacturer, or therapeutic use
- Drug images and visual documentation
- Analysis of drug composition, purity, and potency
- Interaction and contraindication tracking

### 2. Student Learning Platform
- Interactive training modules with multiple difficulty levels
- Progress tracking and performance analytics
- Personalized notes and study materials
- Quiz system with automated scoring
- Certificate generation for completed modules

### 3. Industry Quality Control
- Quality assurance tracking for drug batches
- Manufacturing record management
- Regulatory compliance monitoring (FDA, EMA, WHO)
- Automated report generation
- Batch tracking and audit trails

### 4. Prescription Upload & Medicine Recommendation
- AI-powered prescription analysis
- Upload prescription images (JPG, PNG, PDF)
- Automatic medicine recommendations based on medical conditions
- Alternative drug suggestions
- Prescription status tracking (Pending, Processing, Completed, Cancelled)
- Prescription history management
- Delivery information collection

### 5. Health Question Smart Routing
- Ask health experts directly from the platform
- Multiple urgency levels (Email, Phone, Urgent)
- Email integration with pre-filled forms
- WhatsApp integration for phone consultations
- Emergency routing for critical situations
- Direct communication channels

### 6. Advanced Analysis System
- Therapeutic indication analysis
- Drug substitution recommendations
- Similar drug identification
- Category-based drug grouping

### 7. Administrative Tools
- Separate admin authentication system
- Drug database management
- User role management (Students, Industry Professionals, Educators)
- Content moderation and approval workflows

## 🛠️ Technology Stack

### Backend Framework
- **Django 4.2.7**: High-level Python web framework
- **SQLite3**: Lightweight database for data storage

### Frontend Technologies
- **Bootstrap 5**: Responsive CSS framework for modern UI
- **Crispy Forms**: Enhanced form rendering
- **HTML5/CSS3**: Structure and styling
- **JavaScript**: Interactive functionality

### Key Libraries
- **Pillow**: Image processing and management
- **django-crispy-forms**: Enhanced form rendering
- **python-decouple**: Environment variable management

## 📁 Project Structure

```
Source Code/
├── drug_analyzer/          # Main Django project configuration
│   ├── settings.py         # Application settings
│   ├── urls.py             # URL routing configuration
│   └── wsgi.py             # WSGI configuration
├── drugs/                  # Drug database application
│   ├── models.py           # Drug data models
│   ├── views.py            # Drug-related views
│   ├── forms.py            # User input forms
│   └── urls.py             # Drug module URLs
├── students/               # Student learning application
│   ├── models.py           # Student profile models
│   ├── views.py            # Student dashboard views
│   └── templates/          # Student-specific templates
├── industry/               # Industry management application
│   ├── models.py           # Quality control models
│   ├── views.py            # Industry dashboard views
│   └── templates/          # Industry-specific templates
├── training/               # Training module application
│   ├── models.py           # Training and quiz models
│   ├── views.py            # Training module views
│   └── templates/          # Training templates
├── templates/              # Shared HTML templates
├── static/                 # CSS and static files
└── requirements.txt        # Python dependencies
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional, for version control)

### Quick Start Scripts

#### Windows Users
```bash
# Complete setup (one-time)
setup.bat

# Run the application
run.bat
```

#### Linux/Mac Users
```bash
# Complete setup (one-time)
chmod +x setup.sh
./setup.sh

# Run the application
chmod +x run.sh
./run.sh
```

### Manual Installation

#### 1. Install Python Dependencies
```bash
# Navigate to the Source Code directory
cd Source\ Code

# Install required packages
pip install -r requirements.txt
```

#### 2. Set Up Database
```bash
# Run database migrations
python manage.py migrate

# Create admin account (optional)
python manage.py create_admin
```

#### 3. Load Initial Data
```bash
# Load sample drug data
python manage.py load_drugs
```

#### 4. Start Development Server
```bash
# Local development
python manage.py runserver

# Or use the provided batch/shell files
run.bat  # Windows
./run.sh # Linux/Mac
```

#### 5. Access the Application
- Open your web browser
- Navigate to: `http://127.0.0.1:8000`
- Login with admin credentials

### External Access (Optional)

#### Using Ngrok for Remote Access
```bash
# Install ngrok from https://ngrok.com/download
# Configure with your authtoken
ngrok config add-authtoken YOUR_TOKEN

# Start Django on all interfaces
python manage.py runserver 0.0.0.0:8000

# In another terminal, start ngrok
ngrok http 8000

# Share the generated ngrok URL with others
```

See `NGROK_SETUP_GUIDE.md` for detailed ngrok configuration.

## 👥 User Roles & Features

### Student Users
- Browse comprehensive drug database
- Access training modules at different difficulty levels
- Take interactive quizzes to test knowledge
- Create and manage personal notes
- Track learning progress and achievements
- View performance statistics
- Upload prescriptions for medicine recommendations
- Ask health questions to experts

### Industry Professionals
- Manage drug manufacturing records
- Record quality control test results
- Track regulatory compliance status
- Generate production and quality reports
- Monitor batch production data
- Maintain audit trails
- Access prescription management system

### Patients/General Users
- Upload prescription images for analysis
- Receive AI-powered medicine recommendations
- Track prescription status and history
- Ask health questions with smart routing
- Access health tips and educational content
- Browse drug information
- Contact health experts via email, phone, or urgent channels

### Administrators
- Manage drug database entries
- Approve user registrations
- Create and manage training content
- Monitor system usage statistics
- Configure system settings
- Manage user permissions

## 🔐 Security Features

- **Password Hashing**: Secure password storage using Django's password hashers
- **Session Management**: Secure session handling with expiration
- **CSRF Protection**: Cross-site request forgery protection
- **SQL Injection Protection**: Django ORM prevents SQL injection attacks
- **Authentication**: User authentication and authorization
- **Role-Based Access**: Different access levels for different user types

## 📊 Database Schema

### Core Models
- **DrugCategory**: Pharmaceutical drug categories
- **Drug**: Individual drug information and specifications
- **DrugAnalysis**: Laboratory analysis results
- **DrugImage**: Visual documentation for drugs
- **Prescription**: Uploaded prescription records with AI recommendations
- **PrescriptionImage**: Prescription image files

### User Management
- **User**: Standard Django user model
- **StudentProfile**: Extended student information
- **IndustryProfile**: Extended industry professional information
- **Admin**: Separate admin authentication

### Training System
- **TrainingModule**: Educational modules
- **Lesson**: Individual lessons within modules
- **Quiz**: Assessment quizzes
- **QuizQuestion**: Quiz questions and answers
- **TrainingProgress**: User progress tracking

## 🧪 Testing & Quality Assurance

### Manual Testing
- User registration and login flows
- Drug search and filtering functionality
- Training module completion
- Quiz submission and scoring
- Admin panel operations

### Database Testing
- Data integrity verification
- Foreign key relationships
- Query optimization
- Migration testing

## 📈 Future Enhancements

### Planned Features
- OCR integration for automatic prescription text extraction
- Drug interaction checker with real-time warnings
- Price comparison across different manufacturers
- Direct ordering and payment integration
- Prescription refill reminders
- Pharmacist live chat consultation
- Insurance coverage verification
- Real-time delivery tracking
- RESTful API for mobile app integration
- Real-time notifications system
- Advanced analytics dashboard with visualizations
- Export functionality (PDF, Excel reports)
- Multi-language support (Hindi, Telugu, Tamil, etc.)
- Integration with external drug databases (FDA, WHO)
- AI chatbot for instant drug queries

### Technical Improvements
- Implement Redis caching for better performance
- Add comprehensive unit and integration tests
- Docker containerization for easy deployment
- CI/CD pipeline setup with GitHub Actions
- PostgreSQL migration for production scalability
- Kubernetes orchestration for cloud deployment
- Enhanced security features (2FA, rate limiting)
- Performance optimization and load testing

## 🤝 Contributing

This is an educational project. Contributions are welcome for:
- Bug fixes
- Feature enhancements
- Documentation improvements
- Code optimization

## 📄 License

This project is developed for educational purposes.

## 👨‍💻 Author Information

**Project**: Drug Analyzer System - AI MediCare Pharmacy  
**Institution**: Educational Project  
**Contact**: avinashchowdary1223ra@gmail.com  
**Phone**: +91-9515222383  
**Year**: 2024-2026  
**Purpose**: Educational Project & Pharmaceutical Management System

## 📞 Support & Contact

For questions, issues, or support:

### Contact Information
- **Phone/WhatsApp**: +91-9515222383
- **Email**: avinashchowdary1223ra@gmail.com
- **Emergency Support**: Available for urgent health questions

### Documentation
- Review project documentation in `Project Documentation/` folder
- Check feature-specific guides:
  - `PRESCRIPTION_UPLOAD_FEATURE.md` - Prescription system guide
  - `HEALTH_QUESTION_FEATURE.md` - Health question routing
  - `NGROK_SETUP_GUIDE.md` - External access setup
  - `PRESCRIPTION_QUICK_START.md` - Quick start guide
  - `PROJECT_DOCUMENTATION.md` - Complete project docs
- Django documentation: https://docs.djangoproject.com
- Bootstrap documentation: https://getbootstrap.com/docs/

---

## 💡 Usage Tips

### For Students
1. Start with basic training modules to build foundation
2. Take notes on important drug interactions
3. Use the quiz system to reinforce learning
4. Track your progress to identify areas for improvement
5. Upload prescriptions to learn about real-world medications
6. Ask health questions to clarify doubts

### For Industry Professionals
1. Always record batch information accurately
2. Document all quality control procedures
3. Maintain up-to-date regulatory compliance records
4. Generate regular reports for management review
5. Use prescription analytics for market insights

### For Patients
1. Upload clear, well-lit prescription images
2. Provide accurate medical condition information
3. Use email for non-urgent health questions
4. Select phone option for consultation callbacks
5. Choose urgent only for critical situations requiring immediate attention
6. Review AI recommendations carefully
7. Track prescription status for delivery updates

### For Educators
1. Create training modules with clear learning objectives
2. Design quizzes that assess understanding
3. Monitor student progress through analytics
4. Update content regularly to reflect current standards

---

## 📱 Key URLs & Access Points

### Main Application
- **Homepage**: `http://127.0.0.1:8000/`
- **Drug Database**: `http://127.0.0.1:8000/drugs/`
- **Drug Analysis**: `http://127.0.0.1:8000/drugs/analysis-system/`

### AI / ML Features
- **ML Dashboard**: `http://127.0.0.1:8000/drugs/ml/`
- **Symptom Checker**: `http://127.0.0.1:8000/drugs/symptom-checker/`

### Prescription System
- **Upload Prescription**: `http://127.0.0.1:8000/drugs/upload-prescription/`
- **My Prescriptions**: `http://127.0.0.1:8000/drugs/my-prescriptions/`
- **Prescription Recommendations**: `http://127.0.0.1:8000/drugs/prescription/{id}/recommendations/`

### Health & Support
- **Ask Health Expert**: `http://127.0.0.1:8000/drugs/health-tips/`
- **Help Center**: `http://127.0.0.1:8000/drugs/help/`
- **Contact Us**: `http://127.0.0.1:8000/drugs/contact/`

### Admin Panel
- **Admin Login**: `http://127.0.0.1:8000/admin-panel/login/`
- **Admin Dashboard**: `http://127.0.0.1:8000/admin-panel/dashboard/`

---

## 🆕 Recent Updates

### Latest Features (2024-2026)
- ✅ **ML Engine**: TF-IDF + Cosine Similarity, Content-Based Filtering, Naive Bayes Classifier
- ✅ **AI/ML Dashboard**: Dedicated page at `/drugs/ml/` showcasing all 3 algorithms
- ✅ **Symptom Checker**: Naive Bayes-powered drug category prediction from symptoms
- ✅ **Prescription Upload System**: AI-powered medicine recommendations
- ✅ **Health Question Routing**: Smart email/WhatsApp integration
- ✅ **Ngrok Integration**: External access for demos and mobile testing
- ✅ **Status Tracking**: Real-time prescription status monitoring
- ✅ **Enhanced UI**: Compact navbar, improved navigation and user experience
- ✅ **Quiz System**: 10 questions per module with timer
- ✅ **Progress Tracking**: Dynamic progress indicators
- ✅ **Mobile Responsive**: Optimized for all device sizes

---

**Note**: This system is designed for educational and demonstration purposes. The AI recommendation system provides suggestions based on medical conditions and drug database matching. Always consult qualified healthcare professionals and licensed pharmacists for medical advice, diagnosis, and treatment. For medical emergencies, call 108 or 112 immediately.

## 🎯 Quick Links

- 📚 [Complete Documentation](PROJECT_DOCUMENTATION.md)
- 💊 [Prescription Upload Guide](PRESCRIPTION_QUICK_START.md)
- 🏥 [Health Question Feature](HEALTH_QUESTION_FEATURE.md)
- 🌐 [Ngrok Setup Guide](NGROK_SETUP_GUIDE.md)
- 📖 [Base Paper](Base%20Paper/Drug%20Analyzer%20System-%20An%20Integrated%20Platform%20for%20Pharmaceutical%20Education%20and%20Industry%20Management.pdf)

---

**Status**: ✅ Fully Functional | **Version**: 2.0 | **Last Updated**: March 2026

