"""
Management command to add quizzes for modules 3-6
"""
from django.core.management.base import BaseCommand
from training.models import TrainingModule, Quiz, QuizQuestion, QuizOption


class Command(BaseCommand):
    help = 'Adds quizzes with 10 questions for modules 3-6'

    def handle(self, *args, **kwargs):
        self.stdout.write('Adding quizzes for modules 3-6...')

        # Get modules
        try:
            module3 = TrainingModule.objects.get(title='Advanced Drug Interactions')
            module4 = TrainingModule.objects.get(title='Pharmaceutical Regulatory Standards')
            module5 = TrainingModule.objects.get(title='Pharmaceutical Analysis Techniques')
            module6 = TrainingModule.objects.get(title='Clinical Pharmacology Essentials')
        except TrainingModule.DoesNotExist as e:
            self.stdout.write(self.style.ERROR(f'Module not found: {e}'))
            return

        # Delete old quizzes and create new ones
        module3.quizzes.all().delete()
        module4.quizzes.all().delete()
        module5.quizzes.all().delete()
        module6.quizzes.all().delete()

        # Create quiz for Module 3: Advanced Drug Interactions
        quiz3 = Quiz.objects.create(
            module=module3,
            title='Advanced Drug Interactions Assessment',
            description='Test your knowledge of complex drug interactions and pharmacokinetics',
            passing_score=75,
            max_attempts=3,
            time_limit_minutes=25,
            is_active=True
        )

        questions_module3 = [
            {
                'text': 'What is the primary mechanism of pharmacokinetic drug interactions?',
                'options': [
                    ('Alteration of ADME processes', True),
                    ('Receptor competition', False),
                    ('Enzyme activation', False),
                    ('Protein synthesis inhibition', False)
                ]
            },
            {
                'text': 'Which CYP450 enzyme is responsible for metabolizing the most drugs?',
                'options': [
                    ('CYP3A4', True),
                    ('CYP2D6', False),
                    ('CYP1A2', False),
                    ('CYP2C9', False)
                ]
            },
            {
                'text': 'What happens when a CYP450 inhibitor is co-administered with a substrate drug?',
                'options': [
                    ('Substrate drug levels increase', True),
                    ('Substrate drug levels decrease', False),
                    ('No change in drug levels', False),
                    ('Faster drug elimination', False)
                ]
            },
            {
                'text': 'Which drug is a classic example of a CYP450 inducer?',
                'options': [
                    ('Rifampin', True),
                    ('Ketoconazole', False),
                    ('Cimetidine', False),
                    ('Grapefruit juice', False)
                ]
            },
            {
                'text': 'What type of interaction occurs when two drugs compete for the same receptor?',
                'options': [
                    ('Pharmacodynamic interaction', True),
                    ('Pharmacokinetic interaction', False),
                    ('Pharmaceutical interaction', False),
                    ('Metabolic interaction', False)
                ]
            },
            {
                'text': 'Which transporter protein is commonly involved in drug-drug interactions?',
                'options': [
                    ('P-glycoprotein (P-gp)', True),
                    ('Hemoglobin', False),
                    ('Albumin', False),
                    ('Transferrin', False)
                ]
            },
            {
                'text': 'What is the effect of St. John\'s Wort on drug metabolism?',
                'options': [
                    ('Induces CYP3A4, decreasing drug levels', True),
                    ('Inhibits CYP3A4, increasing drug levels', False),
                    ('No effect on drug metabolism', False),
                    ('Blocks drug absorption', False)
                ]
            },
            {
                'text': 'Which parameter describes the time it takes for drug concentration to decrease by half?',
                'options': [
                    ('Half-life (t½)', True),
                    ('Clearance (CL)', False),
                    ('Volume of distribution (Vd)', False),
                    ('Bioavailability (F)', False)
                ]
            },
            {
                'text': 'What is a synergistic drug interaction?',
                'options': [
                    ('Combined effect greater than sum of individual effects', True),
                    ('Combined effect less than sum of individual effects', False),
                    ('No interaction between drugs', False),
                    ('One drug cancels the other', False)
                ]
            },
            {
                'text': 'Which food-drug interaction requires avoiding tyramine-rich foods?',
                'options': [
                    ('MAO inhibitors', True),
                    ('Beta-blockers', False),
                    ('ACE inhibitors', False),
                    ('Statins', False)
                ]
            }
        ]

        for i, q_data in enumerate(questions_module3, 1):
            question = QuizQuestion.objects.create(
                quiz=quiz3,
                question_text=q_data['text'],
                question_type='multiple_choice',
                order=i,
                points=10
            )
            for j, (opt_text, is_correct) in enumerate(q_data['options'], 1):
                QuizOption.objects.create(
                    question=question,
                    option_text=opt_text,
                    is_correct=is_correct,
                    order=j
                )

        self.stdout.write(self.style.SUCCESS(f'Created quiz with 10 questions for {module3.title}'))

        # Create quiz for Module 4: Pharmaceutical Regulatory Standards
        quiz4 = Quiz.objects.create(
            module=module4,
            title='Regulatory Standards and GMP Quiz',
            description='Assess your understanding of FDA regulations and quality standards',
            passing_score=75,
            max_attempts=3,
            time_limit_minutes=25,
            is_active=True
        )

        questions_module4 = [
            {
                'text': 'What does FDA stand for?',
                'options': [
                    ('Food and Drug Administration', True),
                    ('Federal Drug Authority', False),
                    ('Food Development Agency', False),
                    ('Federal Distribution Administration', False)
                ]
            },
            {
                'text': 'How many phases are there in clinical drug trials before FDA approval?',
                'options': [
                    ('Three phases (I, II, III)', True),
                    ('Two phases', False),
                    ('Four phases', False),
                    ('Five phases', False)
                ]
            },
            {
                'text': 'What does GMP stand for?',
                'options': [
                    ('Good Manufacturing Practices', True),
                    ('General Medical Procedures', False),
                    ('Global Manufacturing Protocol', False),
                    ('Guaranteed Medicine Production', False)
                ]
            },
            {
                'text': 'What is the primary purpose of Phase I clinical trials?',
                'options': [
                    ('Safety and dosage determination', True),
                    ('Efficacy testing', False),
                    ('Long-term safety monitoring', False),
                    ('Marketing approval', False)
                ]
            },
            {
                'text': 'What does IND stand for in drug development?',
                'options': [
                    ('Investigational New Drug', True),
                    ('International New Development', False),
                    ('Industrial New Design', False),
                    ('Innovative New Discovery', False)
                ]
            },
            {
                'text': 'What is the typical duration of FDA standard review for a New Drug Application?',
                'options': [
                    ('10 months', True),
                    ('6 months', False),
                    ('12 months', False),
                    ('24 months', False)
                ]
            },
            {
                'text': 'What does CAPA stand for in quality management?',
                'options': [
                    ('Corrective and Preventive Action', True),
                    ('Clinical Assessment and Product Analysis', False),
                    ('Compliance and Performance Audit', False),
                    ('Chemical Analysis and Purity Assessment', False)
                ]
            },
            {
                'text': 'Which ICH guideline covers analytical method validation?',
                'options': [
                    ('ICH Q2(R1)', True),
                    ('ICH Q1A', False),
                    ('ICH Q3D', False),
                    ('ICH Q10', False)
                ]
            },
            {
                'text': 'What is the purpose of process validation in GMP?',
                'options': [
                    ('Demonstrate consistent production of quality product', True),
                    ('Reduce manufacturing costs', False),
                    ('Speed up production', False),
                    ('Eliminate quality control testing', False)
                ]
            },
            {
                'text': 'What does the "Black Box Warning" on a drug label indicate?',
                'options': [
                    ('Serious or life-threatening risks', True),
                    ('Drug is expensive', False),
                    ('Requires refrigeration', False),
                    ('Generic version available', False)
                ]
            }
        ]

        for i, q_data in enumerate(questions_module4, 1):
            question = QuizQuestion.objects.create(
                quiz=quiz4,
                question_text=q_data['text'],
                question_type='multiple_choice',
                order=i,
                points=10
            )
            for j, (opt_text, is_correct) in enumerate(q_data['options'], 1):
                QuizOption.objects.create(
                    question=question,
                    option_text=opt_text,
                    is_correct=is_correct,
                    order=j
                )

        self.stdout.write(self.style.SUCCESS(f'Created quiz with 10 questions for {module4.title}'))

        # Create quiz for Module 5: Pharmaceutical Analysis Techniques
        quiz5 = Quiz.objects.create(
            module=module5,
            title='Analytical Techniques Assessment',
            description='Test your knowledge of chromatography, spectroscopy, and quality control',
            passing_score=75,
            max_attempts=3,
            time_limit_minutes=30,
            is_active=True
        )

        questions_module5 = [
            {
                'text': 'What does HPLC stand for?',
                'options': [
                    ('High-Performance Liquid Chromatography', True),
                    ('High-Pressure Laboratory Chemistry', False),
                    ('Hybrid Pharmaceutical Liquid Compound', False),
                    ('High-Purity Liquid Concentration', False)
                ]
            },
            {
                'text': 'Which HPLC mode is most commonly used in pharmaceutical analysis?',
                'options': [
                    ('Reverse Phase (RP-HPLC)', True),
                    ('Normal Phase', False),
                    ('Ion Exchange', False),
                    ('Size Exclusion', False)
                ]
            },
            {
                'text': 'What does UV stand for in UV-Visible spectroscopy?',
                'options': [
                    ('Ultraviolet', True),
                    ('Universal Validation', False),
                    ('Ultra Vacuum', False),
                    ('Unified Volume', False)
                ]
            },
            {
                'text': 'What is the Beer-Lambert Law used for?',
                'options': [
                    ('Relating absorbance to concentration', True),
                    ('Calculating pH', False),
                    ('Measuring temperature', False),
                    ('Determining molecular weight', False)
                ]
            },
            {
                'text': 'Which detector is most commonly used in HPLC?',
                'options': [
                    ('UV-Visible detector', True),
                    ('Flame ionization detector', False),
                    ('Thermal conductivity detector', False),
                    ('Electron capture detector', False)
                ]
            },
            {
                'text': 'What does IR spectroscopy primarily detect?',
                'options': [
                    ('Molecular vibrations and functional groups', True),
                    ('Atomic mass', False),
                    ('Electrical conductivity', False),
                    ('Magnetic properties', False)
                ]
            },
            {
                'text': 'What is the purpose of system suitability testing?',
                'options': [
                    ('Verify system performance before analysis', True),
                    ('Clean the equipment', False),
                    ('Calibrate the balance', False),
                    ('Test operator skills', False)
                ]
            },
            {
                'text': 'What does LOD stand for in analytical validation?',
                'options': [
                    ('Limit of Detection', True),
                    ('Level of Dissolution', False),
                    ('Laboratory Operations Document', False),
                    ('Linear Optical Density', False)
                ]
            },
            {
                'text': 'Which technique is used for separating volatile compounds?',
                'options': [
                    ('Gas Chromatography (GC)', True),
                    ('Thin Layer Chromatography (TLC)', False),
                    ('Ion Exchange Chromatography', False),
                    ('Size Exclusion Chromatography', False)
                ]
            },
            {
                'text': 'What is the minimum correlation coefficient (r) typically required for linearity in method validation?',
                'options': [
                    ('0.999', True),
                    ('0.900', False),
                    ('0.850', False),
                    ('0.750', False)
                ]
            }
        ]

        for i, q_data in enumerate(questions_module5, 1):
            question = QuizQuestion.objects.create(
                quiz=quiz5,
                question_text=q_data['text'],
                question_type='multiple_choice',
                order=i,
                points=10
            )
            for j, (opt_text, is_correct) in enumerate(q_data['options'], 1):
                QuizOption.objects.create(
                    question=question,
                    option_text=opt_text,
                    is_correct=is_correct,
                    order=j
                )

        self.stdout.write(self.style.SUCCESS(f'Created quiz with 10 questions for {module5.title}'))

        # Create quiz for Module 6: Clinical Pharmacology Essentials
        quiz6 = Quiz.objects.create(
            module=module6,
            title='Clinical Pharmacology Quiz',
            description='Evaluate your understanding of clinical drug applications and patient care',
            passing_score=75,
            max_attempts=3,
            time_limit_minutes=25,
            is_active=True
        )

        questions_module6 = [
            {
                'text': 'What is clinical pharmacology?',
                'options': [
                    ('Application of pharmacological principles in clinical settings', True),
                    ('Study of drug manufacturing', False),
                    ('Analysis of drug prices', False),
                    ('Marketing of pharmaceuticals', False)
                ]
            },
            {
                'text': 'What does TDM stand for in clinical practice?',
                'options': [
                    ('Therapeutic Drug Monitoring', True),
                    ('Total Drug Management', False),
                    ('Timed Dose Medication', False),
                    ('Treatment Decision Making', False)
                ]
            },
            {
                'text': 'Which drug requires regular therapeutic drug monitoring due to narrow therapeutic index?',
                'options': [
                    ('Warfarin', True),
                    ('Aspirin', False),
                    ('Ibuprofen', False),
                    ('Acetaminophen', False)
                ]
            },
            {
                'text': 'What is the therapeutic index?',
                'options': [
                    ('Ratio of toxic dose to therapeutic dose', True),
                    ('Number of patients treated', False),
                    ('Cost of therapy', False),
                    ('Duration of treatment', False)
                ]
            },
            {
                'text': 'What is polypharmacy?',
                'options': [
                    ('Use of multiple medications by a patient', True),
                    ('Study of multiple diseases', False),
                    ('Multiple pharmacy locations', False),
                    ('Various drug formulations', False)
                ]
            },
            {
                'text': 'Which patient population typically requires dose adjustments due to altered pharmacokinetics?',
                'options': [
                    ('Elderly patients', True),
                    ('Middle-aged adults', False),
                    ('Teenagers', False),
                    ('Young adults', False)
                ]
            },
            {
                'text': 'What is the primary concern with drugs that have a narrow therapeutic index?',
                'options': [
                    ('Small difference between therapeutic and toxic doses', True),
                    ('High cost', False),
                    ('Difficult to manufacture', False),
                    ('Require refrigeration', False)
                ]
            },
            {
                'text': 'What does INR stand for in warfarin monitoring?',
                'options': [
                    ('International Normalized Ratio', True),
                    ('Internal Nutrition Rate', False),
                    ('Intensive Nursing Requirement', False),
                    ('Integrated Network Response', False)
                ]
            },
            {
                'text': 'Which organ is primarily responsible for drug metabolism?',
                'options': [
                    ('Liver', True),
                    ('Kidney', False),
                    ('Heart', False),
                    ('Lungs', False)
                ]
            },
            {
                'text': 'What is the primary route of drug excretion?',
                'options': [
                    ('Renal (kidney)', True),
                    ('Pulmonary (lungs)', False),
                    ('Dermal (skin)', False),
                    ('Salivary (saliva)', False)
                ]
            }
        ]

        for i, q_data in enumerate(questions_module6, 1):
            question = QuizQuestion.objects.create(
                quiz=quiz6,
                question_text=q_data['text'],
                question_type='multiple_choice',
                order=i,
                points=10
            )
            for j, (opt_text, is_correct) in enumerate(q_data['options'], 1):
                QuizOption.objects.create(
                    question=question,
                    option_text=opt_text,
                    is_correct=is_correct,
                    order=j
                )

        self.stdout.write(self.style.SUCCESS(f'Created quiz with 10 questions for {module6.title}'))

        self.stdout.write(self.style.SUCCESS('Successfully added quizzes for all modules 3-6!'))
        self.stdout.write(self.style.SUCCESS('Total quizzes created: 4'))
        self.stdout.write(self.style.SUCCESS('Total questions: 40 (10 per module)'))
