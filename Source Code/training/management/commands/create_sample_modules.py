"""
Management command to create sample training modules
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from training.models import TrainingModule, Lesson, Quiz, QuizQuestion, QuizOption

User = get_user_model()


class Command(BaseCommand):
    help = 'Creates sample training modules with lessons and quizzes'

    def handle(self, *args, **kwargs):
        self.stdout.write('Creating sample training modules...')

        # Get or create admin user
        admin_user = User.objects.filter(is_staff=True).first()
        if not admin_user:
            admin_user = User.objects.create_superuser(
                username='admin',
                email='admin@example.com',
                password='admin123'
            )

        # Module 1: Basic Drug Knowledge
        module1, created = TrainingModule.objects.get_or_create(
            title='Introduction to Pharmacology',
            defaults={
                'description': 'Learn the fundamental concepts of pharmacology, including drug classification, mechanisms of action, and basic terminology used in pharmaceutical sciences.',
                'module_type': 'basic',
                'difficulty_level': 1,
                'estimated_duration': 45,
                'learning_objectives': 'Understand basic drug concepts, Learn drug classification, Master pharmaceutical terminology',
                'prerequisites': 'None',
                'is_active': True,
                'created_by': admin_user
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created module: {module1.title}'))

        # Module 2: Drug Safety
        module2, created = TrainingModule.objects.get_or_create(
            title='Drug Safety and Adverse Reactions',
            defaults={
                'description': 'Comprehensive guide to understanding drug safety, identifying adverse reactions, and implementing proper safety protocols in pharmaceutical practice.',
                'module_type': 'safety',
                'difficulty_level': 2,
                'estimated_duration': 60,
                'learning_objectives': 'Identify adverse drug reactions, Understand safety protocols, Learn reporting procedures',
                'prerequisites': 'Basic Pharmacology',
                'is_active': True,
                'created_by': admin_user
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created module: {module2.title}'))

        # Module 3: Advanced Pharmacology
        module3, created = TrainingModule.objects.get_or_create(
            title='Advanced Drug Interactions',
            defaults={
                'description': 'Deep dive into complex drug interactions, pharmacokinetics, and pharmacodynamics. Learn to predict and manage drug-drug interactions in clinical settings.',
                'module_type': 'advanced',
                'difficulty_level': 4,
                'estimated_duration': 90,
                'learning_objectives': 'Master drug interactions, Understand pharmacokinetics, Apply clinical knowledge',
                'prerequisites': 'Introduction to Pharmacology, Drug Safety',
                'is_active': True,
                'created_by': admin_user
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created module: {module3.title}'))

        # Module 4: Regulatory Compliance
        module4, created = TrainingModule.objects.get_or_create(
            title='Pharmaceutical Regulatory Standards',
            defaults={
                'description': 'Learn about FDA regulations, GMP standards, and compliance requirements in the pharmaceutical industry. Essential for industry professionals.',
                'module_type': 'regulatory',
                'difficulty_level': 3,
                'estimated_duration': 75,
                'learning_objectives': 'Understand FDA regulations, Learn GMP standards, Master compliance procedures',
                'prerequisites': 'Basic Drug Knowledge',
                'is_active': True,
                'created_by': admin_user
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created module: {module4.title}'))

        # Module 5: Drug Analysis
        module5, created = TrainingModule.objects.get_or_create(
            title='Pharmaceutical Analysis Techniques',
            defaults={
                'description': 'Master modern analytical techniques used in pharmaceutical quality control, including HPLC, spectroscopy, and chromatography methods.',
                'module_type': 'analysis',
                'difficulty_level': 4,
                'estimated_duration': 120,
                'learning_objectives': 'Learn analytical methods, Master HPLC techniques, Understand quality control',
                'prerequisites': 'Advanced Pharmacology',
                'is_active': True,
                'created_by': admin_user
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created module: {module5.title}'))

        # Module 6: Clinical Pharmacology
        module6, created = TrainingModule.objects.get_or_create(
            title='Clinical Pharmacology Essentials',
            defaults={
                'description': 'Apply pharmacological principles in clinical settings. Learn patient assessment, drug selection, and therapeutic monitoring.',
                'module_type': 'advanced',
                'difficulty_level': 3,
                'estimated_duration': 80,
                'learning_objectives': 'Apply clinical knowledge, Learn patient assessment, Master therapeutic monitoring',
                'prerequisites': 'Introduction to Pharmacology',
                'is_active': True,
                'created_by': admin_user
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created module: {module6.title}'))

        # Delete old lessons and recreate with new content
        module1.lessons.all().delete()
        if True:
            lessons_data = [
                {
                    'title': 'What is Pharmacology?',
                    'content': '''Pharmacology is the branch of medicine and biology concerned with the study of drug action. It encompasses the study of how drugs interact with biological systems to produce therapeutic effects.

**Definition and Scope:**
Pharmacology is derived from the Greek words "pharmakon" (drug) and "logos" (study). It is a comprehensive science that bridges chemistry, biology, and medicine to understand how drugs work in the body.

**Key Areas of Study:**

1. **Pharmacodynamics**: How drugs affect the body
   - Mechanism of action
   - Drug-receptor interactions
   - Dose-response relationships
   - Therapeutic and toxic effects

2. **Pharmacokinetics**: How the body affects drugs
   - Absorption: How drugs enter the bloodstream
   - Distribution: How drugs spread throughout the body
   - Metabolism: How drugs are broken down
   - Excretion: How drugs are eliminated from the body

3. **Pharmacotherapeutics**: The use of drugs in treating diseases
   - Drug selection for specific conditions
   - Dosing regimens
   - Monitoring therapeutic outcomes
   - Managing adverse effects

**Importance in Healthcare:**

Pharmacology is essential for healthcare professionals because it:
- Enables rational drug prescribing
- Helps predict drug interactions
- Guides dosage adjustments
- Improves patient safety
- Supports evidence-based medicine

**Historical Context:**
The field has evolved from ancient herbal remedies to modern molecular pharmacology, incorporating advances in genetics, biotechnology, and personalized medicine.

**Career Applications:**
Understanding pharmacology is crucial for:
- Physicians and prescribers
- Pharmacists and pharmacy technicians
- Nurses and healthcare providers
- Pharmaceutical researchers
- Regulatory affairs professionals''',
                    'order': 1,
                    'duration_minutes': 15
                },
                {
                    'title': 'Drug Classification Systems',
                    'content': '''Drugs can be classified in multiple ways to help healthcare professionals understand their properties, uses, and effects. Understanding these classification systems is fundamental to pharmacology.

**1. Classification by Chemical Structure:**

Drugs with similar chemical structures often have similar properties and effects. Examples include:
- **Beta-lactam antibiotics**: Penicillins, cephalosporins (contain beta-lactam ring)
- **Benzodiazepines**: Diazepam, lorazepam (contain benzene and diazepine rings)
- **Opioids**: Morphine, codeine (contain phenanthrene structure)

**2. Classification by Mechanism of Action:**

This system groups drugs based on how they produce their effects:
- **Enzyme inhibitors**: ACE inhibitors (block angiotensin-converting enzyme)
- **Receptor agonists**: Beta-agonists (stimulate beta-adrenergic receptors)
- **Receptor antagonists**: H2 blockers (block histamine receptors)
- **Ion channel modulators**: Calcium channel blockers

**3. Classification by Therapeutic Use:**

Organized by the condition they treat:
- **Cardiovascular drugs**: Antihypertensives, antiarrhythmics, anticoagulants
- **Antimicrobials**: Antibiotics, antivirals, antifungals
- **CNS drugs**: Antidepressants, antipsychotics, anxiolytics
- **Analgesics**: NSAIDs, opioids, local anesthetics

**4. Classification by Body System:**

Based on the organ system affected:
- **Respiratory system**: Bronchodilators, antitussives, expectorants
- **Gastrointestinal system**: Antacids, laxatives, antiemetics
- **Endocrine system**: Insulin, thyroid hormones, corticosteroids

**5. Legal/Regulatory Classification:**

- **Prescription drugs**: Require healthcare provider authorization
- **Over-the-counter (OTC)**: Available without prescription
- **Controlled substances**: Regulated due to abuse potential (Schedule I-V)

**Practical Applications:**

Understanding drug classification helps in:
- Predicting drug effects and side effects
- Identifying potential drug interactions
- Selecting appropriate alternatives
- Organizing pharmaceutical knowledge
- Facilitating drug information retrieval

**Example: Aspirin Classification:**
- Chemical: Salicylate
- Mechanism: COX enzyme inhibitor
- Therapeutic: Analgesic, antipyretic, anti-inflammatory, antiplatelet
- System: Affects multiple systems
- Legal: OTC medication''',
                    'order': 2,
                    'duration_minutes': 20
                },
                {
                    'title': 'Routes of Drug Administration',
                    'content': '''The route of drug administration significantly affects the drug's onset, duration, and intensity of action. Choosing the appropriate route is crucial for optimal therapeutic outcomes.

**1. Enteral Routes (Through the GI Tract):**

**Oral (PO - Per Os):**
- Most common and convenient route
- Advantages: Easy, safe, economical, self-administered
- Disadvantages: Slow onset, first-pass metabolism, variable absorption
- Examples: Tablets, capsules, liquids
- Considerations: Food interactions, patient compliance

**Sublingual (SL):**
- Drug placed under the tongue
- Advantages: Rapid absorption, bypasses first-pass metabolism
- Disadvantages: Limited to small doses, unpleasant taste
- Examples: Nitroglycerin for angina

**Buccal:**
- Drug placed between cheek and gum
- Similar advantages to sublingual
- Examples: Nicotine gum, certain hormone preparations

**Rectal (PR):**
- Drug inserted into rectum
- Advantages: Useful when oral route unavailable, partial bypass of first-pass
- Disadvantages: Erratic absorption, patient discomfort
- Examples: Suppositories, enemas

**2. Parenteral Routes (Bypassing the GI Tract):**

**Intravenous (IV):**
- Direct injection into vein
- Advantages: Immediate effect, 100% bioavailability, precise dosing
- Disadvantages: Requires sterile technique, risk of infection, irreversible
- Uses: Emergency situations, continuous infusions
- Examples: Antibiotics, chemotherapy, fluids

**Intramuscular (IM):**
- Injection into muscle tissue
- Advantages: Faster than oral, depot formulations possible
- Disadvantages: Painful, requires trained personnel
- Common sites: Deltoid, gluteus, vastus lateralis
- Examples: Vaccines, vitamin B12, some antibiotics

**Subcutaneous (SC/SQ):**
- Injection under the skin
- Advantages: Self-administration possible, sustained release
- Disadvantages: Limited volume, slower than IM
- Examples: Insulin, heparin, some vaccines

**Intradermal (ID):**
- Injection into dermis
- Uses: Allergy testing, TB testing, local anesthesia
- Very small volumes only

**3. Topical Routes:**

**Transdermal:**
- Drug absorbed through intact skin
- Advantages: Sustained release, bypasses first-pass, convenient
- Disadvantages: Slow onset, skin irritation possible
- Examples: Nicotine patches, fentanyl patches, hormone patches

**Inhalation:**
- Drug inhaled into lungs
- Advantages: Rapid onset, direct delivery to lungs, lower systemic dose
- Disadvantages: Requires proper technique, device dependent
- Examples: Asthma inhalers, anesthetics

**Ophthalmic:**
- Applied to the eye
- Examples: Eye drops, ointments for glaucoma, infections

**Otic:**
- Applied to the ear
- Examples: Ear drops for infections, wax removal

**Nasal:**
- Applied to nasal mucosa
- Advantages: Rapid absorption, bypasses first-pass
- Examples: Decongestants, some vaccines

**4. Special Routes:**

**Intrathecal:**
- Injection into spinal canal
- Uses: Spinal anesthesia, chemotherapy

**Intraperitoneal:**
- Injection into peritoneal cavity
- Uses: Dialysis, some chemotherapy

**Factors Affecting Route Selection:**

1. **Drug properties**: Stability, solubility, molecular size
2. **Patient factors**: Age, consciousness, compliance
3. **Desired effect**: Local vs. systemic, onset speed
4. **Clinical situation**: Emergency vs. chronic treatment
5. **Practical considerations**: Cost, availability, expertise

**Bioavailability Comparison:**
- IV: 100%
- IM/SC: 75-100%
- Oral: 5-100% (highly variable)
- Rectal: 30-50%
- Transdermal: Variable, sustained

Understanding these routes enables healthcare providers to optimize drug therapy for each patient's specific needs.''',
                    'order': 3,
                    'duration_minutes': 25
                }
            ]
            
            for lesson_data in lessons_data:
                Lesson.objects.create(module=module1, **lesson_data)
            
            self.stdout.write(self.style.SUCCESS(f'Created {len(lessons_data)} lessons for {module1.title}'))

        # Delete old lessons and recreate with new content
        module2.lessons.all().delete()
        if True:
            lessons_data = [
                {
                    'title': 'Understanding Adverse Drug Reactions',
                    'content': '''Adverse Drug Reactions (ADRs) are harmful or unintended responses to medications that occur at normal therapeutic doses. Understanding ADRs is critical for patient safety and effective pharmacotherapy.

**Definition and Classification:**

An Adverse Drug Reaction is defined by the WHO as "a response to a drug that is noxious and unintended and occurs at doses normally used in humans for prophylaxis, diagnosis, or therapy of disease."

**Types of Adverse Drug Reactions:**

**Type A (Augmented) Reactions:**
- Predictable based on drug's pharmacology
- Dose-dependent
- Common and usually mild
- Examples:
  * Drowsiness from antihistamines
  * Bleeding from anticoagulants
  * Hypoglycemia from insulin
  * Dry mouth from anticholinergics

**Type B (Bizarre) Reactions:**
- Unpredictable and not related to pharmacology
- Not dose-dependent
- Rare but often serious
- Examples:
  * Anaphylaxis to penicillin
  * Stevens-Johnson syndrome
  * Malignant hyperthermia
  * Drug-induced lupus

**Type C (Chronic) Reactions:**
- Related to cumulative dose
- Occur with prolonged use
- Examples:
  * Osteoporosis from corticosteroids
  * Tardive dyskinesia from antipsychotics
  * Nephrotoxicity from NSAIDs

**Type D (Delayed) Reactions:**
- Occur after prolonged latency
- May appear after drug discontinuation
- Examples:
  * Carcinogenesis
  * Teratogenesis (birth defects)
  * Second malignancies from chemotherapy

**Type E (End-of-use) Reactions:**
- Withdrawal reactions
- Occur after drug discontinuation
- Examples:
  * Rebound hypertension after stopping beta-blockers
  * Withdrawal seizures from benzodiazepines
  * Adrenal crisis after stopping corticosteroids

**Severity Classification:**

**Mild ADRs:**
- Require no treatment or antidote
- May not require discontinuation
- Examples: Mild nausea, headache, drowsiness

**Moderate ADRs:**
- Require treatment or drug discontinuation
- May prolong hospitalization
- Examples: Moderate rash, diarrhea, dizziness

**Severe ADRs:**
- Life-threatening or cause permanent damage
- Require hospitalization or intensive treatment
- Examples: Anaphylaxis, liver failure, agranulocytosis

**Risk Factors for ADRs:**

1. **Patient factors:**
   - Age (elderly and pediatric patients)
   - Gender (women more susceptible)
   - Genetic polymorphisms
   - Pregnancy and lactation
   - Renal or hepatic impairment
   - Multiple comorbidities

2. **Drug factors:**
   - Narrow therapeutic index
   - Multiple drug therapy (polypharmacy)
   - High doses
   - Long duration of therapy

3. **Environmental factors:**
   - Drug-food interactions
   - Drug-herb interactions
   - Alcohol consumption
   - Smoking

**Recognition and Assessment:**

Healthcare providers should:
- Take thorough medication histories
- Monitor for signs and symptoms
- Use causality assessment tools (Naranjo scale)
- Document all suspected ADRs
- Differentiate ADRs from disease progression

**Prevention Strategies:**

1. Prescribe only when necessary
2. Use lowest effective dose
3. Consider patient-specific factors
4. Monitor high-risk patients closely
5. Educate patients about potential ADRs
6. Review medication lists regularly
7. Use clinical decision support systems

Understanding ADRs enables healthcare professionals to optimize drug therapy while minimizing patient harm.''',
                    'order': 1,
                    'duration_minutes': 25
                },
                {
                    'title': 'Drug Safety Monitoring and Pharmacovigilance',
                    'content': '''Pharmacovigilance is the science and activities relating to the detection, assessment, understanding, and prevention of adverse effects or any other drug-related problems. It is essential for maintaining public health and ensuring drug safety.

**What is Pharmacovigilance?**

Pharmacovigilance (PV) encompasses:
- Monitoring drug safety throughout its lifecycle
- Detecting previously unknown adverse reactions
- Identifying risk factors and mechanisms
- Quantifying risk-benefit relationships
- Communicating safety information
- Taking regulatory action when needed

**Why is Pharmacovigilance Important?**

1. **Pre-market limitations:**
   - Clinical trials involve limited patient numbers (typically 3,000-5,000)
   - Short duration (months to few years)
   - Exclude vulnerable populations (pregnant women, children, elderly)
   - Controlled conditions don't reflect real-world use
   - Rare ADRs may not be detected

2. **Post-market surveillance:**
   - Monitors millions of patients
   - Long-term safety assessment
   - Real-world effectiveness
   - Drug interactions in diverse populations
   - Identifies rare but serious ADRs

**Pharmacovigilance Systems:**

**1. Spontaneous Reporting Systems:**

The cornerstone of pharmacovigilance:
- Healthcare professionals and patients report suspected ADRs
- Voluntary and passive surveillance
- Examples: FDA MedWatch, WHO VigiBase, EMA EudraVigilance

**Advantages:**
- Cost-effective
- Covers entire population
- Detects rare events
- Long-term monitoring

**Limitations:**
- Underreporting (only 1-10% of ADRs reported)
- Reporting bias
- Incomplete information
- Cannot establish causality definitively

**2. Active Surveillance:**

Proactive data collection:
- Sentinel systems
- Electronic health record monitoring
- Prescription event monitoring
- Registry studies

**3. Comparative Observational Studies:**
- Cohort studies
- Case-control studies
- Database analyses

**ADR Reporting Process:**

**Who Should Report?**
- Physicians and prescribers
- Pharmacists
- Nurses and healthcare providers
- Patients and caregivers
- Pharmaceutical companies (mandatory)

**What to Report?**
- All serious ADRs
- Unexpected ADRs for known drugs
- All ADRs for new drugs (first 5 years)
- Medication errors leading to harm
- Therapeutic failures
- Drug quality issues

**How to Report?**

1. **Collect information:**
   - Patient demographics (age, gender, weight)
   - Suspected drug(s) with doses and dates
   - ADR description with onset and outcome
   - Concomitant medications
   - Medical history and lab results

2. **Submit report:**
   - Online reporting portals
   - Paper forms
   - Phone hotlines
   - Mobile apps

3. **Follow-up:**
   - Provide additional information if requested
   - Report outcome updates

**Signal Detection and Assessment:**

**Signal:** Information suggesting a possible causal relationship between a drug and an adverse event.

**Signal detection methods:**
- Data mining algorithms
- Disproportionality analysis
- Statistical pattern recognition
- Expert review

**Causality Assessment:**

Determining if a drug caused the ADR using:

**Naranjo Algorithm:**
- Scoring system (0-13 points)
- Definite (≥9), Probable (5-8), Possible (1-4), Doubtful (≤0)

**WHO-UMC Causality Categories:**
- Certain, Probable/Likely, Possible, Unlikely, Conditional/Unclassified, Unassessable

**Factors considered:**
- Temporal relationship
- Dechallenge (improvement after stopping)
- Rechallenge (recurrence after restarting)
- Alternative explanations
- Previous reports
- Biological plausibility

**Risk Management:**

**Risk Minimization Strategies:**

1. **Product labeling:**
   - Warnings and precautions
   - Contraindications
   - Dosing recommendations

2. **Risk Evaluation and Mitigation Strategies (REMS):**
   - Medication guides
   - Patient-prescriber agreements
   - Restricted distribution programs
   - Monitoring requirements

3. **Dear Healthcare Provider letters:**
   - Safety communications
   - Updated recommendations

4. **Regulatory actions:**
   - Label changes
   - Restricted indications
   - Market withdrawal (if necessary)

**Healthcare Provider Responsibilities:**

1. Stay informed about drug safety updates
2. Report suspected ADRs promptly
3. Educate patients about potential risks
4. Monitor patients for ADRs
5. Document ADRs in medical records
6. Participate in risk management programs
7. Use clinical decision support tools

**Patient Education:**

Empower patients to:
- Recognize potential ADRs
- Report symptoms promptly
- Keep medication lists updated
- Understand risk-benefit balance
- Participate in monitoring programs

**Global Pharmacovigilance:**

**WHO Programme for International Drug Monitoring:**
- 150+ member countries
- VigiBase database (>25 million reports)
- International collaboration
- Signal sharing and assessment

Effective pharmacovigilance protects public health by ensuring that the benefits of medicines outweigh their risks throughout their lifecycle.''',
                    'order': 2,
                    'duration_minutes': 30
                },
                {
                    'title': 'Managing Drug Interactions',
                    'content': '''Drug interactions occur when the effects of one drug are altered by the presence of another drug, food, beverage, or environmental factor. Understanding and managing these interactions is crucial for safe and effective pharmacotherapy.

**Types of Drug Interactions:**

**1. Drug-Drug Interactions (DDIs):**

**Pharmacokinetic Interactions:**
Affect drug absorption, distribution, metabolism, or excretion (ADME):

**Absorption interactions:**
- Chelation: Tetracyclines + calcium/iron (reduced absorption)
- pH changes: Antacids + ketoconazole (reduced absorption)
- Motility changes: Opioids + metoclopramide (altered absorption rate)

**Distribution interactions:**
- Protein binding displacement: Warfarin + aspirin (increased free warfarin)
- Tissue binding competition: Digoxin + quinidine (increased digoxin levels)

**Metabolism interactions:**
- **CYP450 enzyme inhibition:**
  * Inhibitor blocks enzyme → increased substrate levels
  * Example: Ketoconazole (inhibitor) + simvastatin (substrate) → increased statin toxicity risk
  * Common inhibitors: Azole antifungals, macrolides, grapefruit juice, protease inhibitors

- **CYP450 enzyme induction:**
  * Inducer increases enzyme → decreased substrate levels
  * Example: Rifampin (inducer) + oral contraceptives → contraceptive failure
  * Common inducers: Rifampin, carbamazepine, phenytoin, St. John's wort

**Excretion interactions:**
- Renal tubular secretion: Probenecid + penicillin (increased penicillin levels)
- Urinary pH: Sodium bicarbonate + aspirin (increased aspirin excretion)

**Pharmacodynamic Interactions:**
Affect drug effects at the site of action:

**Additive effects:**
- Two drugs with similar effects
- Example: Alcohol + benzodiazepines → enhanced CNS depression

**Synergistic effects:**
- Combined effect greater than sum of individual effects
- Example: Beta-lactam + aminoglycoside antibiotics → enhanced bacterial killing

**Antagonistic effects:**
- One drug opposes another's effect
- Example: Beta-blockers + beta-agonists → reduced bronchodilation

**2. Drug-Food Interactions:**

**Food affecting drug absorption:**
- **Increased absorption:**
  * Griseofulvin with fatty meals
  * Fat-soluble vitamins with dietary fat

- **Decreased absorption:**
  * Tetracyclines with dairy products
  * Levothyroxine with high-fiber foods
  * Iron with tea/coffee (tannins)

- **Timing matters:**
  * Some drugs require empty stomach (alendronate)
  * Others need food to reduce GI upset (NSAIDs)

**Food affecting drug metabolism:**
- **Grapefruit juice:**
  * Inhibits CYP3A4 in intestinal wall
  * Increases levels of: Statins, calcium channel blockers, immunosuppressants
  * Effect lasts 24-72 hours

- **Tyramine-rich foods:**
  * Aged cheese, cured meats, fermented foods
  * With MAO inhibitors → hypertensive crisis

- **Vitamin K-rich foods:**
  * Green leafy vegetables
  * Antagonize warfarin effect

**3. Drug-Herb Interactions:**

**St. John's Wort:**
- Potent CYP450 inducer
- Reduces levels of: Oral contraceptives, warfarin, immunosuppressants, HIV medications

**Ginkgo biloba:**
- Antiplatelet effects
- Increased bleeding risk with anticoagulants

**Garlic supplements:**
- Antiplatelet effects
- May affect anticoagulants

**Ginseng:**
- May affect blood glucose
- Interaction with warfarin reported

**4. Drug-Disease Interactions:**

Drugs that worsen existing conditions:
- Beta-blockers in asthma (bronchospasm)
- NSAIDs in heart failure (fluid retention)
- Anticholinergics in glaucoma (increased intraocular pressure)
- Corticosteroids in diabetes (hyperglycemia)

**Clinical Significance of Interactions:**

**Major interactions:**
- Life-threatening or cause permanent damage
- Require immediate intervention
- Example: Warfarin + aspirin (severe bleeding risk)

**Moderate interactions:**
- May cause clinical deterioration
- Require monitoring or dose adjustment
- Example: Digoxin + amiodarone (increased digoxin toxicity)

**Minor interactions:**
- Limited clinical significance
- May not require intervention
- Example: Antacids + H2 blockers (reduced H2 blocker absorption)

**Risk Factors for Drug Interactions:**

1. **Polypharmacy:** Taking multiple medications (≥5 drugs)
2. **Age:** Elderly patients (altered pharmacokinetics)
3. **Comorbidities:** Multiple disease states
4. **Narrow therapeutic index drugs:** Warfarin, digoxin, phenytoin, lithium
5. **Genetic factors:** CYP450 polymorphisms
6. **Organ dysfunction:** Hepatic or renal impairment

**Identifying Drug Interactions:**

**Tools and resources:**
- Drug interaction databases (Micromedex, Lexicomp)
- Clinical decision support systems
- Pharmacy software alerts
- Mobile apps
- Reference books

**Patient assessment:**
- Complete medication history (including OTC, herbs, supplements)
- Dietary habits
- Alcohol and tobacco use
- Medical conditions
- Previous adverse reactions

**Managing Drug Interactions:**

**Prevention strategies:**

1. **Avoid the combination:**
   - Use alternative drugs
   - Choose drugs with fewer interactions

2. **Adjust doses:**
   - Reduce dose of affected drug
   - Separate administration times

3. **Monitor closely:**
   - Therapeutic drug monitoring
   - Clinical assessment
   - Laboratory tests

4. **Patient education:**
   - Inform about interaction risks
   - Advise on timing of administration
   - Warn about food/beverage restrictions

**Specific management examples:**

**Warfarin interactions:**
- Monitor INR more frequently
- Adjust warfarin dose as needed
- Educate about vitamin K intake consistency

**Statin + CYP3A4 inhibitor:**
- Use lower statin dose
- Consider alternative statin (pravastatin, rosuvastatin)
- Monitor for myopathy symptoms

**Antibiotic + oral contraceptive:**
- Advise backup contraception
- Consider alternative antibiotic if possible

**Documentation:**

- Record all medications (prescription, OTC, herbs)
- Document identified interactions
- Note management strategies implemented
- Communicate with all healthcare providers

**Healthcare Team Collaboration:**

- Physicians prescribe appropriately
- Pharmacists screen for interactions
- Nurses monitor for adverse effects
- Patients report all medications and symptoms

**Key Takeaways:**

1. Drug interactions are common and potentially serious
2. Multiple types exist (drug-drug, drug-food, drug-herb, drug-disease)
3. Risk increases with polypharmacy and patient complexity
4. Prevention through careful prescribing and monitoring
5. Patient education is essential
6. Use available tools and resources
7. Interdisciplinary collaboration improves outcomes

Effective management of drug interactions requires vigilance, knowledge, and proactive communication among all members of the healthcare team.''',
                    'order': 3,
                    'duration_minutes': 30
                }
            ]
            
            for lesson_data in lessons_data:
                Lesson.objects.create(module=module2, **lesson_data)
            
            self.stdout.write(self.style.SUCCESS(f'Created {len(lessons_data)} lessons for {module2.title}'))

        # Delete old quizzes and recreate with new questions
        module1.quizzes.all().delete()
        if True:
            quiz = Quiz.objects.create(
                module=module1,
                title='Pharmacology Basics Quiz',
                description='Test your understanding of basic pharmacology concepts',
                passing_score=70,
                max_attempts=3,
                time_limit_minutes=15,
                is_active=True
            )

            # Question 1
            q1 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='What is the primary focus of pharmacology?',
                question_type='multiple_choice',
                order=1,
                points=10
            )
            QuizOption.objects.create(question=q1, option_text='Study of drugs and their effects', is_correct=True, order=1)
            QuizOption.objects.create(question=q1, option_text='Study of diseases', is_correct=False, order=2)
            QuizOption.objects.create(question=q1, option_text='Study of anatomy', is_correct=False, order=3)
            QuizOption.objects.create(question=q1, option_text='Study of genetics', is_correct=False, order=4)

            # Question 2
            q2 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='Which route of administration provides the fastest drug absorption?',
                question_type='multiple_choice',
                order=2,
                points=10
            )
            QuizOption.objects.create(question=q2, option_text='Intravenous', is_correct=True, order=1)
            QuizOption.objects.create(question=q2, option_text='Oral', is_correct=False, order=2)
            QuizOption.objects.create(question=q2, option_text='Topical', is_correct=False, order=3)
            QuizOption.objects.create(question=q2, option_text='Intramuscular', is_correct=False, order=4)

            # Question 3
            q3 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='What does pharmacokinetics study?',
                question_type='multiple_choice',
                order=3,
                points=10
            )
            QuizOption.objects.create(question=q3, option_text='How the body affects drugs (ADME)', is_correct=True, order=1)
            QuizOption.objects.create(question=q3, option_text='How drugs affect the body', is_correct=False, order=2)
            QuizOption.objects.create(question=q3, option_text='Drug manufacturing processes', is_correct=False, order=3)
            QuizOption.objects.create(question=q3, option_text='Drug pricing and economics', is_correct=False, order=4)

            # Question 4
            q4 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='Which classification system groups drugs by the condition they treat?',
                question_type='multiple_choice',
                order=4,
                points=10
            )
            QuizOption.objects.create(question=q4, option_text='Therapeutic classification', is_correct=True, order=1)
            QuizOption.objects.create(question=q4, option_text='Chemical structure classification', is_correct=False, order=2)
            QuizOption.objects.create(question=q4, option_text='Mechanism of action classification', is_correct=False, order=3)
            QuizOption.objects.create(question=q4, option_text='Legal classification', is_correct=False, order=4)

            # Question 5
            q5 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='What is the main advantage of sublingual drug administration?',
                question_type='multiple_choice',
                order=5,
                points=10
            )
            QuizOption.objects.create(question=q5, option_text='Bypasses first-pass metabolism and rapid absorption', is_correct=True, order=1)
            QuizOption.objects.create(question=q5, option_text='Can administer large volumes', is_correct=False, order=2)
            QuizOption.objects.create(question=q5, option_text='Painless and convenient for all drugs', is_correct=False, order=3)
            QuizOption.objects.create(question=q5, option_text='Provides sustained release over days', is_correct=False, order=4)

            # Question 6
            q6 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='Which of the following is an example of a parenteral route of administration?',
                question_type='multiple_choice',
                order=6,
                points=10
            )
            QuizOption.objects.create(question=q6, option_text='Intramuscular injection', is_correct=True, order=1)
            QuizOption.objects.create(question=q6, option_text='Oral tablets', is_correct=False, order=2)
            QuizOption.objects.create(question=q6, option_text='Rectal suppository', is_correct=False, order=3)
            QuizOption.objects.create(question=q6, option_text='Sublingual spray', is_correct=False, order=4)

            # Question 7
            q7 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='What does ADME stand for in pharmacokinetics?',
                question_type='multiple_choice',
                order=7,
                points=10
            )
            QuizOption.objects.create(question=q7, option_text='Absorption, Distribution, Metabolism, Excretion', is_correct=True, order=1)
            QuizOption.objects.create(question=q7, option_text='Administration, Dosage, Monitoring, Evaluation', is_correct=False, order=2)
            QuizOption.objects.create(question=q7, option_text='Analysis, Detection, Measurement, Examination', is_correct=False, order=3)
            QuizOption.objects.create(question=q7, option_text='Adverse, Drug, Medical, Effects', is_correct=False, order=4)

            # Question 8
            q8 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='Which route of administration has 100% bioavailability?',
                question_type='multiple_choice',
                order=8,
                points=10
            )
            QuizOption.objects.create(question=q8, option_text='Intravenous (IV)', is_correct=True, order=1)
            QuizOption.objects.create(question=q8, option_text='Oral', is_correct=False, order=2)
            QuizOption.objects.create(question=q8, option_text='Intramuscular', is_correct=False, order=3)
            QuizOption.objects.create(question=q8, option_text='Subcutaneous', is_correct=False, order=4)

            # Question 9
            q9 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='What is the main advantage of transdermal drug delivery?',
                question_type='multiple_choice',
                order=9,
                points=10
            )
            QuizOption.objects.create(question=q9, option_text='Sustained release and bypasses first-pass metabolism', is_correct=True, order=1)
            QuizOption.objects.create(question=q9, option_text='Immediate onset of action', is_correct=False, order=2)
            QuizOption.objects.create(question=q9, option_text='Can deliver large drug molecules', is_correct=False, order=3)
            QuizOption.objects.create(question=q9, option_text='No risk of skin irritation', is_correct=False, order=4)

            # Question 10
            q10 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='Which classification system groups drugs like penicillins and cephalosporins together?',
                question_type='multiple_choice',
                order=10,
                points=10
            )
            QuizOption.objects.create(question=q10, option_text='Chemical structure classification', is_correct=True, order=1)
            QuizOption.objects.create(question=q10, option_text='Therapeutic classification', is_correct=False, order=2)
            QuizOption.objects.create(question=q10, option_text='Body system classification', is_correct=False, order=3)
            QuizOption.objects.create(question=q10, option_text='Legal classification', is_correct=False, order=4)

            self.stdout.write(self.style.SUCCESS(f'Created quiz with 10 questions for {module1.title}'))

        # Delete old quizzes and recreate with new questions
        module2.quizzes.all().delete()
        if True:
            quiz = Quiz.objects.create(
                module=module2,
                title='Drug Safety Assessment',
                description='Evaluate your knowledge of drug safety and adverse reactions',
                passing_score=75,
                max_attempts=3,
                time_limit_minutes=20,
                is_active=True
            )

            # Question 1
            q1 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='What is an adverse drug reaction (ADR)?',
                question_type='multiple_choice',
                order=1,
                points=15
            )
            QuizOption.objects.create(question=q1, option_text='Any harmful or unintended response to a drug', is_correct=True, order=1)
            QuizOption.objects.create(question=q1, option_text='Expected therapeutic effect', is_correct=False, order=2)
            QuizOption.objects.create(question=q1, option_text='Drug interaction', is_correct=False, order=3)
            QuizOption.objects.create(question=q1, option_text='Medication error', is_correct=False, order=4)

            # Question 2
            q2 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='Which type of ADR is predictable and dose-dependent?',
                question_type='multiple_choice',
                order=2,
                points=15
            )
            QuizOption.objects.create(question=q2, option_text='Type A (Augmented)', is_correct=True, order=1)
            QuizOption.objects.create(question=q2, option_text='Type B (Bizarre)', is_correct=False, order=2)
            QuizOption.objects.create(question=q2, option_text='Type C (Chronic)', is_correct=False, order=3)
            QuizOption.objects.create(question=q2, option_text='Type D (Delayed)', is_correct=False, order=4)

            # Question 3
            q3 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='What is the primary purpose of pharmacovigilance?',
                question_type='multiple_choice',
                order=3,
                points=15
            )
            QuizOption.objects.create(question=q3, option_text='Detection, assessment, and prevention of adverse drug effects', is_correct=True, order=1)
            QuizOption.objects.create(question=q3, option_text='Drug manufacturing quality control', is_correct=False, order=2)
            QuizOption.objects.create(question=q3, option_text='Drug pricing regulation', is_correct=False, order=3)
            QuizOption.objects.create(question=q3, option_text='Pharmaceutical marketing oversight', is_correct=False, order=4)

            # Question 4
            q4 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='Which enzyme system is most commonly involved in drug-drug interactions?',
                question_type='multiple_choice',
                order=4,
                points=15
            )
            QuizOption.objects.create(question=q4, option_text='Cytochrome P450 (CYP450)', is_correct=True, order=1)
            QuizOption.objects.create(question=q4, option_text='Monoamine oxidase (MAO)', is_correct=False, order=2)
            QuizOption.objects.create(question=q4, option_text='Acetylcholinesterase', is_correct=False, order=3)
            QuizOption.objects.create(question=q4, option_text='Cyclooxygenase (COX)', is_correct=False, order=4)

            # Question 5
            q5 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='What effect does grapefruit juice have on certain medications?',
                question_type='multiple_choice',
                order=5,
                points=15
            )
            QuizOption.objects.create(question=q5, option_text='Inhibits CYP3A4 enzyme, increasing drug levels', is_correct=True, order=1)
            QuizOption.objects.create(question=q5, option_text='Induces CYP3A4 enzyme, decreasing drug levels', is_correct=False, order=2)
            QuizOption.objects.create(question=q5, option_text='Blocks drug absorption in the stomach', is_correct=False, order=3)
            QuizOption.objects.create(question=q5, option_text='Increases renal excretion of drugs', is_correct=False, order=4)

            # Question 6
            q6 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='Who is responsible for reporting adverse drug reactions?',
                question_type='multiple_choice',
                order=6,
                points=10
            )
            QuizOption.objects.create(question=q6, option_text='All healthcare professionals and patients', is_correct=True, order=1)
            QuizOption.objects.create(question=q6, option_text='Only physicians', is_correct=False, order=2)
            QuizOption.objects.create(question=q6, option_text='Only pharmacists', is_correct=False, order=3)
            QuizOption.objects.create(question=q6, option_text='Only pharmaceutical companies', is_correct=False, order=4)

            # Question 7
            q7 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='What is the Naranjo Algorithm used for?',
                question_type='multiple_choice',
                order=7,
                points=10
            )
            QuizOption.objects.create(question=q7, option_text='Assessing causality of adverse drug reactions', is_correct=True, order=1)
            QuizOption.objects.create(question=q7, option_text='Calculating drug dosages', is_correct=False, order=2)
            QuizOption.objects.create(question=q7, option_text='Measuring drug concentrations', is_correct=False, order=3)
            QuizOption.objects.create(question=q7, option_text='Determining drug prices', is_correct=False, order=4)

            # Question 8
            q8 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='Which type of drug interaction occurs when one drug affects the absorption, distribution, metabolism, or excretion of another?',
                question_type='multiple_choice',
                order=8,
                points=10
            )
            QuizOption.objects.create(question=q8, option_text='Pharmacokinetic interaction', is_correct=True, order=1)
            QuizOption.objects.create(question=q8, option_text='Pharmacodynamic interaction', is_correct=False, order=2)
            QuizOption.objects.create(question=q8, option_text='Pharmaceutical interaction', is_correct=False, order=3)
            QuizOption.objects.create(question=q8, option_text='Therapeutic interaction', is_correct=False, order=4)

            # Question 9
            q9 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='What is the effect of enzyme inducers on drug metabolism?',
                question_type='multiple_choice',
                order=9,
                points=10
            )
            QuizOption.objects.create(question=q9, option_text='Increase enzyme activity, decreasing drug levels', is_correct=True, order=1)
            QuizOption.objects.create(question=q9, option_text='Decrease enzyme activity, increasing drug levels', is_correct=False, order=2)
            QuizOption.objects.create(question=q9, option_text='No effect on drug levels', is_correct=False, order=3)
            QuizOption.objects.create(question=q9, option_text='Block drug absorption', is_correct=False, order=4)

            # Question 10
            q10 = QuizQuestion.objects.create(
                quiz=quiz,
                question_text='Which food should be avoided when taking MAO inhibitors?',
                question_type='multiple_choice',
                order=10,
                points=10
            )
            QuizOption.objects.create(question=q10, option_text='Tyramine-rich foods (aged cheese, cured meats)', is_correct=True, order=1)
            QuizOption.objects.create(question=q10, option_text='Fresh fruits and vegetables', is_correct=False, order=2)
            QuizOption.objects.create(question=q10, option_text='Whole grains', is_correct=False, order=3)
            QuizOption.objects.create(question=q10, option_text='Lean proteins', is_correct=False, order=4)

            self.stdout.write(self.style.SUCCESS(f'Created quiz with 10 questions for {module2.title}'))

        # Create lessons for Module 3: Advanced Drug Interactions
        module3.lessons.all().delete()
        if True:
            lessons_data = [
                {
                    'title': 'Pharmacokinetic Principles',
                    'content': '''Pharmacokinetics describes what the body does to a drug, encompassing the processes of absorption, distribution, metabolism, and excretion (ADME). Understanding these principles is essential for predicting drug behavior and optimizing therapy.

**ABSORPTION:**

**Definition:** The process by which a drug enters the bloodstream from its site of administration.

**Factors Affecting Absorption:**

1. **Drug Properties:**
   - Molecular size and weight
   - Lipid solubility (lipophilic drugs cross membranes easily)
   - Ionization state (pH-dependent)
   - Formulation (immediate vs. sustained release)

2. **Route of Administration:**
   - IV: 100% bioavailability (bypasses absorption)
   - Oral: Variable (5-100%) due to first-pass metabolism
   - IM/SC: Generally good absorption
   - Topical: Limited systemic absorption

3. **Physiological Factors:**
   - Blood flow to absorption site
   - Surface area available
   - GI motility and pH
   - Presence of food
   - Disease states (malabsorption syndromes)

**Bioavailability (F):**
- Fraction of administered dose that reaches systemic circulation
- IV bioavailability = 100% (by definition)
- Oral bioavailability affected by:
  * First-pass metabolism in liver
  * Incomplete absorption
  * Drug degradation in GI tract

**DISTRIBUTION:**

**Definition:** The process by which a drug is transported from the bloodstream to tissues and organs.

**Volume of Distribution (Vd):**
- Theoretical volume in which drug is distributed
- Vd = Amount of drug in body / Plasma concentration
- **Low Vd (<15L):** Drug stays in plasma (e.g., warfarin, heparin)
- **Moderate Vd (15-40L):** Distributed to extracellular fluid
- **High Vd (>40L):** Extensively distributed to tissues (e.g., digoxin, chloroquine)

**Factors Affecting Distribution:**

1. **Protein Binding:**
   - Drugs bind to plasma proteins (albumin, α1-acid glycoprotein)
   - Only unbound (free) drug is pharmacologically active
   - Highly protein-bound drugs: Warfarin (99%), phenytoin (90%)
   - Displacement interactions can increase free drug levels

2. **Tissue Binding:**
   - Some drugs accumulate in specific tissues
   - Examples: Digoxin (heart), chloroquine (liver, eyes)

3. **Blood-Brain Barrier (BBB):**
   - Protects CNS from many drugs
   - Only lipophilic, small molecules cross easily
   - P-glycoprotein pumps drugs out of CNS

4. **Placental Barrier:**
   - Most drugs cross to some extent
   - Lipophilic drugs cross more readily
   - Important for fetal safety considerations

**METABOLISM (Biotransformation):**

**Definition:** Chemical modification of drugs, primarily in the liver, to facilitate elimination.

**Phase I Reactions (Functionalization):**
- **Oxidation** (most common): Cytochrome P450 enzymes
- **Reduction:** Less common
- **Hydrolysis:** Esterases, amidases
- Result: Introduction of functional groups (-OH, -NH2, -COOH)
- May produce active, inactive, or toxic metabolites

**Phase II Reactions (Conjugation):**
- **Glucuronidation** (most common)
- **Sulfation**
- **Acetylation**
- **Methylation**
- **Glutathione conjugation**
- Result: More water-soluble, usually inactive metabolites

**Cytochrome P450 (CYP) System:**

Major CYP enzymes and their substrates:
- **CYP3A4** (50% of drug metabolism): Statins, calcium channel blockers, immunosuppressants
- **CYP2D6** (25%): Antidepressants, antipsychotics, beta-blockers
- **CYP2C9**: Warfarin, NSAIDs, phenytoin
- **CYP2C19**: Proton pump inhibitors, clopidogrel
- **CYP1A2**: Caffeine, theophylline, clozapine

**Genetic Polymorphisms:**
- **Poor metabolizers:** Slow metabolism, higher drug levels, increased toxicity risk
- **Extensive metabolizers:** Normal metabolism
- **Ultra-rapid metabolizers:** Fast metabolism, lower drug levels, reduced efficacy

**First-Pass Metabolism:**
- Metabolism before reaching systemic circulation
- Occurs in:
  * Intestinal wall
  * Liver (major site)
- Reduces oral bioavailability
- Examples: Nitroglycerin (extensive), propranolol (significant)

**EXCRETION (Elimination):**

**Definition:** Removal of drugs and metabolites from the body.

**Renal Excretion (Primary Route):**

Three processes:
1. **Glomerular Filtration:**
   - Passive process
   - Only unbound drug filtered
   - GFR = 120 mL/min (normal)

2. **Tubular Secretion:**
   - Active transport
   - Can be saturated
   - Both bound and unbound drug
   - Site of drug interactions (e.g., probenecid + penicillin)

3. **Tubular Reabsorption:**
   - Passive diffusion
   - Lipophilic drugs reabsorbed
   - pH-dependent (ion trapping)

**Factors Affecting Renal Excretion:**
- Renal function (GFR, CrCl)
- Urine pH (affects ionization)
- Urine flow rate
- Age (decreased in elderly and neonates)
- Disease states (renal impairment)

**Biliary Excretion:**
- Drugs excreted in bile → intestine
- Enterohepatic recirculation possible
- Prolongs drug action
- Examples: Oral contraceptives, morphine

**Other Routes:**
- Pulmonary (volatile anesthetics)
- Sweat, saliva (minor)
- Breast milk (important for nursing mothers)

**PHARMACOKINETIC PARAMETERS:**

**Half-Life (t½):**
- Time for plasma concentration to decrease by 50%
- Determines dosing frequency
- **Short t½ (<6h):** Frequent dosing needed
- **Long t½ (>24h):** Once-daily dosing possible
- Steady state reached in 4-5 half-lives

**Clearance (CL):**
- Volume of plasma cleared of drug per unit time
- CL = Vd × ke (elimination rate constant)
- Determines maintenance dose
- Affected by liver and kidney function

**Steady State:**
- Achieved when rate of drug input = rate of elimination
- Plasma concentration remains constant
- Time to steady state = 4-5 half-lives
- Independent of dose or dosing interval

**Loading Dose:**
- Large initial dose to rapidly achieve therapeutic levels
- Loading dose = Vd × Target concentration
- Used for drugs with long half-lives

**Maintenance Dose:**
- Dose to maintain steady-state concentration
- Maintenance dose = CL × Target concentration

**CLINICAL APPLICATIONS:**

1. **Dose Adjustments:**
   - Renal impairment: Reduce dose or extend interval
   - Hepatic impairment: Reduce dose for hepatically cleared drugs
   - Elderly: Consider decreased clearance
   - Pediatrics: Weight-based dosing

2. **Therapeutic Drug Monitoring (TDM):**
   - Narrow therapeutic index drugs
   - Examples: Digoxin, phenytoin, lithium, aminoglycosides
   - Measure plasma levels to optimize therapy

3. **Drug Interactions:**
   - Enzyme induction: Decreased drug levels
   - Enzyme inhibition: Increased drug levels
   - Protein binding displacement: Increased free drug

Understanding pharmacokinetics enables healthcare providers to predict drug behavior, optimize dosing regimens, and anticipate potential problems in special populations.''',
                    'order': 1,
                    'duration_minutes': 35
                },
                {
                    'title': 'Pharmacodynamics and Drug Mechanisms',
                    'content': '''Pharmacodynamics describes what a drug does to the body - the biochemical and physiological effects of drugs and their mechanisms of action. Understanding pharmacodynamics is crucial for predicting therapeutic and adverse effects.

**DRUG-RECEPTOR INTERACTIONS:**

**Receptors:**
- Macromolecular components of cells
- Specific binding sites for drugs and endogenous ligands
- Mediate drug effects through signal transduction

**Types of Receptors:**

1. **G-Protein Coupled Receptors (GPCRs):**
   - Largest receptor family
   - Seven transmembrane domains
   - Coupled to G-proteins (Gs, Gi, Gq)
   - Examples: β-adrenergic, muscarinic, opioid receptors
   - Drugs: Beta-blockers, antihistamines, opioids

2. **Ligand-Gated Ion Channels:**
   - Fast neurotransmission
   - Open/close in response to ligand binding
   - Examples: GABA-A, nicotinic, glutamate receptors
   - Drugs: Benzodiazepines, neuromuscular blockers

3. **Enzyme-Linked Receptors:**
   - Single transmembrane domain
   - Intrinsic or associated enzyme activity
   - Examples: Insulin receptor, growth factor receptors
   - Drugs: Insulin, monoclonal antibodies

4. **Nuclear Receptors:**
   - Intracellular receptors
   - Regulate gene transcription
   - Slow onset, prolonged effects
   - Examples: Steroid, thyroid hormone receptors
   - Drugs: Corticosteroids, thyroid hormones

**DRUG-RECEPTOR BINDING:**

**Affinity:**
- Strength of drug-receptor binding
- Determined by chemical forces
- High affinity = tight binding at low concentrations

**Efficacy (Intrinsic Activity):**
- Ability of drug to activate receptor
- Determines maximal response
- Independent of affinity

**Potency:**
- Dose required to produce effect
- Related to affinity and efficacy
- More potent = lower dose needed
- Does NOT indicate clinical superiority

**TYPES OF DRUG ACTION:**

**1. Agonists:**
- Bind and activate receptors
- Produce biological response
- **Full agonists:** Maximal efficacy (α = 1)
- **Partial agonists:** Submaximal efficacy (0 < α < 1)
  * Can act as antagonists in presence of full agonist
  * Example: Buprenorphine (partial opioid agonist)

**2. Antagonists:**
- Bind receptors without activation
- Block agonist effects
- **Competitive antagonists:**
  * Reversible binding
  * Can be overcome by increasing agonist
  * Parallel rightward shift of dose-response curve
  * Example: Atropine (muscarinic antagonist)
- **Non-competitive antagonists:**
  * Irreversible or allosteric binding
  * Cannot be overcome by agonist
  * Decreased maximal response
  * Example: Phenoxybenzamine (α-blocker)

**3. Inverse Agonists:**
- Bind receptors and produce opposite effect
- Reduce constitutive receptor activity
- Example: Some benzodiazepine derivatives

**DOSE-RESPONSE RELATIONSHIPS:**

**Graded Dose-Response:**
- Continuous response in single subject
- Describes intensity of effect vs. dose

**Key Parameters:**
- **EC50:** Dose producing 50% maximal effect (measure of potency)
- **Emax:** Maximal effect achievable (measure of efficacy)
- **Slope:** Steepness indicates dose range for effect

**Quantal Dose-Response:**
- All-or-none response in population
- Describes frequency of effect vs. dose

**Key Parameters:**
- **ED50:** Dose effective in 50% of population
- **TD50:** Dose toxic in 50% of population
- **LD50:** Dose lethal in 50% of population

**THERAPEUTIC INDEX:**

**Definition:** Measure of drug safety

**Calculations:**
- TI = TD50 / ED50 (or LD50 / ED50)
- **Wide TI (>10):** Relatively safe (e.g., penicillin)
- **Narrow TI (<2):** Dangerous, requires monitoring (e.g., warfarin, digoxin, lithium)

**Therapeutic Window:**
- Dose range between minimum effective and minimum toxic concentrations
- Narrow window requires careful dosing and monitoring

**MECHANISMS OF DRUG ACTION:**

**1. Receptor Activation/Blockade:**
- Most common mechanism
- Examples: Beta-blockers, antihistamines, opioids

**2. Enzyme Inhibition:**
- **Reversible:**
  * Competitive: Statins (HMG-CoA reductase)
  * Non-competitive: Allopurinol (xanthine oxidase)
- **Irreversible:**
  * Aspirin (COX enzyme)
  * Organophosphates (acetylcholinesterase)

**3. Ion Channel Modulation:**
- **Blockers:** Calcium channel blockers, local anesthetics
- **Openers:** Minoxidil (K+ channels)

**4. Transport Protein Inhibition:**
- Proton pump inhibitors (H+/K+-ATPase)
- Digoxin (Na+/K+-ATPase)
- SSRIs (serotonin reuptake transporter)

**5. Physicochemical Actions:**
- Antacids (neutralize acid)
- Osmotic laxatives (retain water)
- Chelating agents (bind metals)

**RECEPTOR REGULATION:**

**Desensitization (Tachyphylaxis):**
- Rapid decrease in response with continued exposure
- Mechanisms:
  * Receptor phosphorylation
  * Receptor internalization
  * Depletion of mediators
- Example: Nitrate tolerance

**Down-Regulation:**
- Decreased receptor number with chronic agonist exposure
- Slower than desensitization
- Example: Beta-receptor down-regulation with chronic beta-agonist use

**Up-Regulation:**
- Increased receptor number with chronic antagonist exposure
- Mechanism of rebound effects
- Example: Beta-receptor up-regulation after beta-blocker withdrawal

**DRUG SELECTIVITY:**

**Selective Drugs:**
- Act on specific receptor subtypes
- Fewer side effects
- Example: Selective β1-blockers (cardioselective)

**Non-Selective Drugs:**
- Act on multiple receptor subtypes
- More side effects but broader effects
- Example: Non-selective β-blockers (affect β1 and β2)

**Selectivity is Dose-Dependent:**
- Selectivity lost at high doses
- Example: Selective β1-blocker affects β2 at high doses

**DRUG COMBINATIONS:**

**Additive Effect:**
- Combined effect = sum of individual effects
- 1 + 1 = 2
- Example: Two antihypertensives with different mechanisms

**Synergism:**
- Combined effect > sum of individual effects
- 1 + 1 = 3
- Example: Beta-lactam + aminoglycoside antibiotics

**Antagonism:**
- One drug opposes another
- 1 + 1 = 0
- Example: Naloxone (opioid antagonist) reverses morphine

**Potentiation:**
- One drug enhances another without own effect
- 0 + 1 = 2
- Example: Carbidopa potentiates levodopa

**CLINICAL IMPLICATIONS:**

1. **Drug Selection:**
   - Consider mechanism of action
   - Match to pathophysiology
   - Anticipate side effects

2. **Dose Optimization:**
   - Start low, titrate to effect
   - Consider therapeutic window
   - Monitor for toxicity

3. **Combination Therapy:**
   - Use complementary mechanisms
   - Reduce individual doses
   - Minimize side effects

4. **Special Populations:**
   - Altered pharmacodynamics in elderly
   - Increased sensitivity to CNS drugs
   - Adjust doses accordingly

Understanding pharmacodynamics enables rational drug selection, dose optimization, and prediction of therapeutic and adverse effects.''',
                    'order': 2,
                    'duration_minutes': 35
                },
                {
                    'title': 'Complex Drug-Drug Interactions',
                    'content': '''Complex drug-drug interactions involve multiple mechanisms and can significantly impact patient outcomes. Advanced understanding enables prediction, prevention, and management of these interactions.

**PHARMACOKINETIC INTERACTIONS (Advanced):**

**1. CYP450-Mediated Interactions:**

**Major CYP Enzymes and Clinical Interactions:**

**CYP3A4 (50% of drug metabolism):**
- **Strong Inhibitors:**
  * Azole antifungals (ketoconazole, itraconazole)
  * Macrolides (clarithromycin, erythromycin)
  * Protease inhibitors (ritonavir)
  * Grapefruit juice
- **Strong Inducers:**
  * Rifampin (most potent)
  * Carbamazepine
  * Phenytoin
  * St. John's Wort
- **Substrates at Risk:**
  * Statins (simvastatin, atorvastatin) → myopathy risk
  * Immunosuppressants (cyclosporine, tacrolimus) → rejection or toxicity
  * Calcium channel blockers → hypotension or loss of effect

**CYP2D6 (25% of drug metabolism):**
- **Genetic polymorphism:** 7-10% are poor metabolizers
- **Inhibitors:** Fluoxetine, paroxetine, quinidine
- **Substrates:**
  * Codeine → morphine (prodrug activation)
  * Tamoxifen → active metabolite
  * Tricyclic antidepressants
  * Beta-blockers (metoprolol, carvedilol)
- **Clinical Impact:** Poor metabolizers have increased side effects; ultra-rapid metabolizers may lack efficacy

**CYP2C9:**
- **Substrates:** Warfarin, phenytoin, NSAIDs
- **Inhibitors:** Fluconazole, amiodarone
- **Inducers:** Rifampin
- **Clinical Impact:** Warfarin interactions → bleeding or clotting

**CYP2C19:**
- **Substrates:** Clopidogrel (prodrug), PPIs
- **Inhibitors:** Omeprazole, fluoxetine
- **Clinical Impact:** Reduced clopidogrel activation → increased cardiovascular events

**Time Course of CYP Interactions:**
- **Inhibition:** Rapid onset (hours to days)
- **Induction:** Slow onset (1-2 weeks), slow offset (1-2 weeks)

**2. P-Glycoprotein (P-gp) Interactions:**

**Function:**
- Efflux transporter
- Limits drug absorption and CNS penetration
- Enhances drug elimination

**P-gp Inhibitors:**
- Verapamil, quinidine, cyclosporine
- Increase substrate levels

**P-gp Inducers:**
- Rifampin, St. John's Wort
- Decrease substrate levels

**P-gp Substrates:**
- Digoxin (classic example)
- Dabigatran
- Many anticancer drugs

**Clinical Example:**
- Verapamil + digoxin → increased digoxin levels → toxicity

**3. Protein Binding Displacement:**

**Mechanism:**
- Drug A displaces drug B from plasma proteins
- Increases free (active) drug B
- Clinically significant only for:
  * Highly protein-bound drugs (>90%)
  * Narrow therapeutic index drugs
  * Low volume of distribution

**Classic Examples:**
- Warfarin displacement → increased bleeding risk
- Phenytoin displacement → toxicity

**Modern Perspective:**
- Less clinically significant than previously thought
- Compensated by increased clearance
- Monitor when combining highly bound drugs

**4. Renal Excretion Interactions:**

**Tubular Secretion Competition:**
- **Probenecid + penicillin:** Decreased penicillin excretion (therapeutic use)
- **NSAIDs + methotrexate:** Decreased methotrexate excretion → toxicity
- **Cimetidine + procainamide:** Decreased procainamide excretion

**Altered Renal Function:**
- **NSAIDs + ACE inhibitors + diuretics:** "Triple whammy" → acute kidney injury
- **Aminoglycosides + vancomycin:** Additive nephrotoxicity

**PHARMACODYNAMIC INTERACTIONS (Advanced):**

**1. Additive/Synergistic Toxicity:**

**CNS Depression:**
- Opioids + benzodiazepines + alcohol
- Synergistic respiratory depression
- High mortality risk

**QT Prolongation:**
- Multiple drugs prolong QT interval
- Additive effect → torsades de pointes
- High-risk drugs:
  * Antiarrhythmics (sotalol, amiodarone)
  * Antipsychotics (haloperidol, ziprasidone)
  * Antibiotics (fluoroquinolones, macrolides)
  * Antiemetics (ondansetron)

**Serotonin Syndrome:**
- Multiple serotonergic drugs
- SSRIs + MAOIs (contraindicated)
- SSRIs + tramadol, linezolid, St. John's Wort
- Symptoms: Agitation, hyperthermia, rigidity, seizures

**Bleeding Risk:**
- Anticoagulants + antiplatelets + NSAIDs
- Multiplicative risk
- Example: Warfarin + aspirin + clopidogrel

**2. Antagonistic Interactions:**

**Opposing Mechanisms:**
- Beta-blockers + beta-agonists (asthma treatment)
- NSAIDs + antihypertensives (reduced BP control)
- Anticholinergics + cholinesterase inhibitors (Alzheimer's)

**3. Indirect Pharmacodynamic Interactions:**

**Electrolyte Disturbances:**
- Diuretics → hypokalemia → increased digoxin toxicity
- Diuretics → hypokalemia → increased QT prolongation

**Altered Gut Flora:**
- Antibiotics → decreased vitamin K production → increased warfarin effect

**SPECIAL INTERACTION SCENARIOS:**

**1. Polypharmacy in Elderly:**
- Average 5-9 medications
- Exponential increase in interaction risk
- Altered pharmacokinetics and pharmacodynamics
- Increased sensitivity to CNS drugs

**2. Critical Care Interactions:**
- Multiple IV drugs
- Hemodynamic instability
- Organ dysfunction
- Rapid changes in drug regimens

**3. Transplant Patients:**
- Narrow therapeutic index immunosuppressants
- Multiple drug interactions
- Consequences: Rejection or toxicity

**PREDICTING AND MANAGING INTERACTIONS:**

**Risk Assessment:**

**High-Risk Drugs:**
- Narrow therapeutic index
- Steep dose-response curve
- Extensive metabolism by single enzyme
- High protein binding

**High-Risk Patients:**
- Polypharmacy (≥5 drugs)
- Multiple comorbidities
- Extremes of age
- Genetic polymorphisms
- Organ dysfunction

**Management Strategies:**

**1. Prevention:**
- Comprehensive medication review
- Use interaction databases
- Consider alternative drugs
- Minimize polypharmacy

**2. Monitoring:**
- Therapeutic drug monitoring (TDM)
- Clinical assessment
- Laboratory tests (INR, drug levels)
- Symptom monitoring

**3. Dose Adjustment:**
- Anticipatory dose reduction
- Gradual titration
- Extended dosing intervals

**4. Timing Separation:**
- Separate administration times
- Useful for absorption interactions
- Example: Levothyroxine 4 hours before calcium

**5. Patient Education:**
- Inform about interaction risks
- Symptoms to report
- Importance of adherence
- Avoid self-medication

**CLINICAL DECISION-MAKING:**

**Interaction Severity Classification:**

**Major (Contraindicated):**
- Life-threatening
- Avoid combination
- Example: MAOIs + SSRIs

**Moderate:**
- Significant clinical impact
- Use with caution and monitoring
- Example: Warfarin + NSAIDs

**Minor:**
- Limited clinical significance
- Usually no intervention needed
- Example: Antacids + H2 blockers

**Benefit-Risk Assessment:**
- Sometimes necessary to use interacting drugs
- Implement intensive monitoring
- Example: Aspirin + clopidogrel in ACS (despite bleeding risk)

**Documentation:**
- Record all medications
- Document interaction assessment
- Note management plan
- Communicate with team

**EMERGING CONCEPTS:**

**1. Pharmacogenomics:**
- Genetic testing for CYP polymorphisms
- Personalized drug selection
- Predict interaction risk

**2. Drug-Disease-Gene Interactions:**
- Complex three-way interactions
- Example: CYP2C19 poor metabolizer + PPI + clopidogrel

**3. Artificial Intelligence:**
- Machine learning for interaction prediction
- Real-time clinical decision support
- Pattern recognition in large datasets

Understanding complex drug interactions requires integration of pharmacokinetic and pharmacodynamic principles, clinical judgment, and systematic monitoring to optimize patient outcomes.''',
                    'order': 3,
                    'duration_minutes': 40
                }
            ]
            
            for lesson_data in lessons_data:
                Lesson.objects.create(module=module3, **lesson_data)
            
            self.stdout.write(self.style.SUCCESS(f'Created {len(lessons_data)} lessons for {module3.title}'))

        self.stdout.write(self.style.SUCCESS('Successfully created all sample training modules!'))
        self.stdout.write(self.style.SUCCESS('Total modules created: 6'))
        self.stdout.write(self.style.SUCCESS('Run the development server and visit /training/ to see the modules'))


        # Create lessons for Module 4: Pharmaceutical Regulatory Standards
        module4.lessons.all().delete()
        if True:
            lessons_data = [
                {
                    'title': 'FDA Regulations and Drug Approval Process',
                    'content': '''The FDA (Food and Drug Administration) regulates drugs in the United States to ensure safety, efficacy, and quality. Understanding the regulatory framework is essential for pharmaceutical professionals.

**FDA MISSION AND AUTHORITY:**

**Mission:**
- Protect public health
- Ensure safety, efficacy, and security of drugs
- Facilitate innovation
- Provide accurate information

**Legal Authority:**
- Federal Food, Drug, and Cosmetic Act (FD&C Act)
- Public Health Service Act
- Prescription Drug User Fee Act (PDUFA)

**DRUG DEVELOPMENT PHASES:**

**Preclinical Research (2-5 years):**
- Laboratory and animal studies
- Assess biological activity
- Evaluate safety profile
- Determine formulation
- No human testing

**Investigational New Drug (IND) Application:**
- Required before human testing
- Contains:
  * Preclinical data
  * Manufacturing information
  * Clinical protocol
  * Investigator qualifications
- FDA has 30 days to review

**CLINICAL TRIALS:**

**Phase I (1-2 years, 20-100 healthy volunteers):**
- **Primary Goal:** Safety and dosage
- First-in-human studies
- Assess:
  * Pharmacokinetics
  * Pharmacodynamics
  * Safe dose range
  * Side effects
- Success rate: ~70% proceed to Phase II

**Phase II (2-3 years, 100-300 patients):**
- **Primary Goal:** Efficacy and side effects
- Patients with target disease
- Assess:
  * Therapeutic efficacy
  * Optimal dosing
  * Common side effects
  * Risk-benefit profile
- Success rate: ~33% proceed to Phase III

**Phase III (3-4 years, 1,000-3,000 patients):**
- **Primary Goal:** Confirm efficacy and monitor adverse reactions
- Large-scale, multicenter trials
- Randomized, controlled, double-blind
- Assess:
  * Efficacy vs. standard treatment
  * Safety in diverse populations
  * Drug interactions
  * Long-term effects
- Success rate: ~25-30% approved

**NEW DRUG APPLICATION (NDA):**

**Contents:**
- All preclinical and clinical data
- Drug composition and manufacturing
- Labeling and packaging
- Patent information
- Proposed indication and dosing

**FDA Review Process:**
- Standard review: 10 months
- Priority review: 6 months (serious conditions, significant improvement)
- FDA may:
  * Approve
  * Request additional information
  * Deny approval

**PHASE IV (Post-Marketing Surveillance):**
- After FDA approval
- Monitor long-term effects
- Detect rare adverse events
- Assess effectiveness in real-world use
- May lead to:
  * Label changes
  * New indications
  * Market withdrawal

**ACCELERATED APPROVAL PATHWAYS:**

**Fast Track Designation:**
- Serious conditions with unmet need
- Facilitates development and review
- More frequent FDA meetings

**Breakthrough Therapy:**
- Preliminary evidence of substantial improvement
- Intensive FDA guidance
- Rolling review of NDA

**Accelerated Approval:**
- Based on surrogate endpoints
- Requires post-approval confirmatory trials
- Example: HIV drugs, cancer therapies

**Priority Review:**
- Significant improvement over existing therapies
- 6-month review timeline

**GENERIC DRUG APPROVAL:**

**Abbreviated New Drug Application (ANDA):**
- No need to repeat clinical trials
- Must demonstrate:
  * Same active ingredient
  * Same strength and dosage form
  * Same route of administration
  * Bioequivalence to brand-name drug

**Bioequivalence:**
- Rate and extent of absorption similar
- 80-125% of reference drug
- Ensures therapeutic equivalence

**REGULATORY COMPLIANCE:**

**Good Manufacturing Practices (GMP):**
- Quality standards for manufacturing
- Ensures:
  * Identity, strength, quality, purity
  * Proper facilities and equipment
  * Trained personnel
  * Quality control systems

**FDA Inspections:**
- Pre-approval inspections
- Routine surveillance
- For-cause inspections
- Consequences of violations:
  * Warning letters
  * Consent decrees
  * Product recalls
  * Criminal prosecution

**DRUG LABELING:**

**Prescription Drug Labeling:**
- Highlights of prescribing information
- Full prescribing information:
  * Indications and usage
  * Dosage and administration
  * Contraindications
  * Warnings and precautions
  * Adverse reactions
  * Drug interactions
  * Use in specific populations
  * Clinical pharmacology

**Boxed Warning (Black Box):**
- Most serious warning
- Significant risks
- Examples: Suicidality with antidepressants, bleeding with anticoagulants

**MEDICATION GUIDES:**
- Patient-friendly information
- Required for drugs with serious risks
- Distributed with each prescription

**ADVERSE EVENT REPORTING:**

**MedWatch:**
- FDA's safety information and adverse event reporting program
- Healthcare professionals and consumers can report
- Voluntary for healthcare professionals
- Mandatory for manufacturers

**Risk Evaluation and Mitigation Strategies (REMS):**
- Required for drugs with serious safety concerns
- May include:
  * Medication guides
  * Communication plans
  * Elements to assure safe use (ETASU)
  * Implementation system

**INTERNATIONAL HARMONIZATION:**

**ICH (International Council for Harmonisation):**
- Harmonizes regulatory requirements
- Regions: US, EU, Japan
- Guidelines for:
  * Quality
  * Safety
  * Efficacy
  * Multidisciplinary topics

Understanding FDA regulations ensures compliance, facilitates drug development, and protects patient safety.''',
                    'order': 1,
                    'duration_minutes': 30
                },
                {
                    'title': 'Good Manufacturing Practices (GMP)',
                    'content': '''Good Manufacturing Practices (GMP) are quality assurance systems ensuring pharmaceutical products are consistently produced and controlled according to quality standards. GMP compliance is mandatory for drug manufacturers.

**GMP FUNDAMENTALS:**

**Definition:**
- System of processes, procedures, and documentation
- Ensures products are consistently produced to quality standards
- Minimizes risks of contamination, mix-ups, and errors

**Regulatory Basis:**
- 21 CFR Part 210 & 211 (US)
- EU GMP Guidelines
- WHO GMP Guidelines
- ICH Q7 (Active Pharmaceutical Ingredients)

**CORE PRINCIPLES:**

**1. Quality Management:**
- Quality is built into the product
- Not just tested at the end
- Management responsibility
- Continuous improvement

**2. Personnel:**
- Adequate number of qualified personnel
- Defined responsibilities
- Appropriate training
- Good hygiene practices
- Health monitoring

**3. Premises and Equipment:**
- Suitable design and construction
- Adequate space
- Proper maintenance
- Calibration and validation
- Cleaning and sanitation

**4. Documentation:**
- Written procedures for all operations
- Batch records
- Deviation reports
- Change control
- "If it's not documented, it didn't happen"

**5. Production:**
- Written procedures
- Validated processes
- In-process controls
- Contamination prevention
- Mix-up prevention

**6. Quality Control:**
- Testing of materials and products
- Validated analytical methods
- Stability testing
- Reference standards
- Out-of-specification investigations

**PERSONNEL REQUIREMENTS:**

**Qualifications:**
- Education and experience appropriate to duties
- Ongoing training programs
- Competency assessment
- Training documentation

**Responsibilities:**
- Quality unit: Independent from production
- Production: Follow procedures
- Quality control: Testing and release
- Quality assurance: System oversight

**Hygiene:**
- Health monitoring programs
- Protective clothing
- Hand washing facilities
- Restrictions for ill personnel
- No eating/drinking in production areas

**FACILITIES AND EQUIPMENT:**

**Facility Design:**
- Adequate space for operations
- Logical flow of materials
- Separate areas for different operations
- Controlled environment (temperature, humidity)
- Pest control program

**Equipment:**
- Appropriate design for intended use
- Easy to clean and maintain
- Calibrated and validated
- Maintenance program
- Equipment logs

**Utilities:**
- Water systems (purified, WFI)
- HVAC systems
- Compressed gases
- Validated and monitored

**DOCUMENTATION SYSTEMS:**

**Standard Operating Procedures (SOPs):**
- Written instructions for routine operations
- Approved by management
- Regularly reviewed and updated
- Training on SOPs required

**Batch Production Records:**
- Document each batch manufactured
- Include:
  * Materials used (lot numbers, quantities)
  * Equipment used
  * Processing steps and times
  * In-process test results
  * Deviations and investigations
  * Signatures and dates

**Specifications:**
- Raw materials
- Packaging materials
- Intermediate products
- Finished products
- Include acceptance criteria

**Master Formulas:**
- Complete manufacturing instructions
- List of all ingredients
- Processing steps
- Equipment to be used
- In-process controls
- Packaging instructions

**PRODUCTION CONTROLS:**

**Material Control:**
- Receipt and testing of raw materials
- Quarantine until approved
- Proper storage conditions
- First-in, first-out (FIFO)
- Expiration date monitoring

**Process Validation:**
- Documented evidence that process consistently produces quality product
- Types:
  * Prospective: Before routine production
  * Concurrent: During routine production
  * Retrospective: Historical data analysis
- Typically 3 consecutive successful batches

**In-Process Controls:**
- Monitoring during production
- Ensures process is in control
- Examples:
  * Weight checks
  * pH measurements
  * Temperature monitoring
  * Visual inspections

**Contamination Control:**
- Cleaning validation
- Dedicated equipment for certain products
- Closed systems where possible
- Environmental monitoring
- Microbial limits

**QUALITY CONTROL:**

**Testing:**
- Identity, strength, quality, purity
- Raw materials, in-process, finished products
- Validated analytical methods
- Reference standards
- Stability testing

**Laboratory Controls:**
- Adequate facilities and equipment
- Qualified personnel
- Written procedures
- Calibrated instruments
- Reagent and standard preparation

**Out-of-Specification (OOS) Results:**
- Investigation required
- Root cause analysis
- Corrective and preventive actions (CAPA)
- Documentation
- May require batch rejection

**CHANGE CONTROL:**

**Purpose:**
- Manage changes systematically
- Assess impact on product quality
- Ensure validation status maintained

**Process:**
1. Change request and justification
2. Risk assessment
3. Approval by quality unit
4. Implementation
5. Verification of effectiveness
6. Documentation

**DEVIATION MANAGEMENT:**

**Definition:**
- Departure from approved procedures or specifications

**Process:**
1. Identification and documentation
2. Investigation
3. Impact assessment
4. Corrective action
5. Preventive action
6. Effectiveness check

**VALIDATION:**

**Types:**
- **Process validation:** Manufacturing process
- **Cleaning validation:** Cleaning procedures
- **Analytical method validation:** Test methods
- **Computer system validation:** Software and systems
- **Equipment qualification:** Installation, operational, performance

**Lifecycle Approach:**
- Stage 1: Process design
- Stage 2: Process qualification
- Stage 3: Continued process verification

**AUDITS AND INSPECTIONS:**

**Internal Audits:**
- Self-inspection program
- Regular schedule
- Independent auditors
- Corrective actions

**Regulatory Inspections:**
- FDA, EMA, other authorities
- Announced or unannounced
- Review of:
  * Facilities
  * Equipment
  * Procedures
  * Records
  * Personnel

**Inspection Outcomes:**
- No action indicated (NAI)
- Voluntary action indicated (VAI)
- Official action indicated (OAI)
- Warning letter
- Consent decree

**QUALITY RISK MANAGEMENT:**

**ICH Q9 Principles:**
- Systematic process
- Based on scientific knowledge
- Linked to patient protection

**Risk Assessment Tools:**
- FMEA (Failure Mode and Effects Analysis)
- HACCP (Hazard Analysis and Critical Control Points)
- Risk ranking
- Ishikawa diagrams

**CONTINUOUS IMPROVEMENT:**

**Quality Metrics:**
- Batch rejection rates
- Deviation frequency
- OOS investigations
- Customer complaints
- Corrective action effectiveness

**CAPA System:**
- Identify problems
- Investigate root causes
- Implement corrections
- Prevent recurrence
- Verify effectiveness

**Pharmaceutical Quality System (PQS):**
- Comprehensive system
- Encompasses all GMP elements
- Management responsibility
- Continuous improvement culture

GMP compliance ensures product quality, patient safety, and regulatory compliance throughout the pharmaceutical manufacturing process.''',
                    'order': 2,
                    'duration_minutes': 35
                },
                {
                    'title': 'Quality Assurance and Compliance',
                    'content': '''Quality Assurance (QA) in pharmaceuticals encompasses all activities ensuring products meet quality standards and regulatory requirements. Compliance is essential for patient safety and business success.

**QUALITY ASSURANCE FUNDAMENTALS:**

**Definition:**
- Wide-ranging concept covering all matters
- Influences or affects product quality
- Sum of organized arrangements
- Objective: Ensure products are fit for intended use

**QA vs. QC:**
- **QA:** Proactive, system-focused, prevents defects
- **QC:** Reactive, product-focused, detects defects

**QUALITY MANAGEMENT SYSTEM (QMS):**

**Components:**
1. **Quality Policy:**
   - Management commitment
   - Customer focus
   - Continuous improvement

2. **Quality Planning:**
   - Quality objectives
   - Resource allocation
   - Process design

3. **Quality Control:**
   - Testing and inspection
   - Specifications
   - Release procedures

4. **Quality Assurance:**
   - System audits
   - Process validation
   - Documentation review

5. **Quality Improvement:**
   - CAPA system
   - Trend analysis
   - Management review

**PHARMACEUTICAL QUALITY SYSTEM (PQS):**

**ICH Q10 Framework:**
- Enhances GMP compliance
- Facilitates continual improvement
- Strengthens link between development and manufacturing
- Enables innovation

**Key Elements:**
- Process performance and product quality monitoring
- Corrective and preventive action system
- Change management system
- Management review of process performance

**DOCUMENTATION HIERARCHY:**

**Level 1: Quality Manual:**
- Company quality policy
- QMS scope
- Organizational structure
- Management responsibility

**Level 2: Procedures (SOPs):**
- How to perform activities
- Who is responsible
- When and where performed

**Level 3: Work Instructions:**
- Detailed step-by-step instructions
- Forms and templates
- Specifications

**Level 4: Records:**
- Evidence of activities performed
- Batch records
- Test results
- Training records

**VALIDATION PROGRAM:**

**Validation Master Plan (VMP):**
- Overall validation strategy
- Scope and objectives
- Organizational structure
- Validation protocols
- Acceptance criteria
- Change control

**Process Validation:**
- **Stage 1: Process Design:**
  * Define process based on development knowledge
  * Identify critical quality attributes (CQAs)
  * Determine critical process parameters (CPPs)

- **Stage 2: Process Qualification:**
  * Design of facility and equipment
  * Operational qualification
  * Performance qualification
  * Typically 3 consecutive successful batches

- **Stage 3: Continued Process Verification:**
  * Ongoing monitoring
  * Statistical process control
  * Annual product review
  * Revalidation when needed

**Cleaning Validation:**
- Demonstrates effective removal of:
  * Previous product
  * Cleaning agents
  * Microorganisms
- Acceptance criteria:
  * Visual cleanliness
  * Residue limits (10 ppm or 1/1000 of therapeutic dose)
  * Microbial limits
- Worst-case approach

**Analytical Method Validation:**
- ICH Q2 guidelines
- Parameters:
  * Specificity
  * Linearity
  * Range
  * Accuracy
  * Precision (repeatability, intermediate precision)
  * Detection limit
  * Quantitation limit
  * Robustness

**CHANGE CONTROL SYSTEM:**

**Types of Changes:**
- **Critical:** Significant impact on quality
- **Major:** Moderate impact
- **Minor:** Minimal impact

**Change Control Process:**
1. **Initiation:**
   - Change request form
   - Description and justification
   - Proposed implementation date

2. **Evaluation:**
   - Impact assessment
   - Risk analysis
   - Validation requirements
   - Regulatory implications

3. **Approval:**
   - Quality unit approval required
   - Management approval for significant changes
   - Regulatory notification if needed

4. **Implementation:**
   - Execute change
   - Update documentation
   - Training if needed

5. **Verification:**
   - Confirm effectiveness
   - Monitor for unintended consequences
   - Close change request

**DEVIATION AND CAPA MANAGEMENT:**

**Deviation Management:**

**Classification:**
- **Critical:** Significant impact on product quality or patient safety
- **Major:** Potential impact on quality
- **Minor:** No impact on quality

**Investigation:**
- Immediate containment
- Root cause analysis tools:
  * 5 Whys
  * Fishbone diagram
  * Fault tree analysis
- Impact assessment
- Batch disposition decision

**CAPA System:**

**Corrective Action:**
- Eliminates cause of detected nonconformity
- Prevents recurrence
- Examples:
  * Procedure revision
  * Equipment repair
  * Retraining

**Preventive Action:**
- Eliminates cause of potential nonconformity
- Proactive approach
- Based on:
  * Trend analysis
  * Risk assessment
  * Industry best practices

**Effectiveness Check:**
- Verify actions resolved issue
- Monitor for recurrence
- Typically 30-90 days after implementation

**COMPLAINT HANDLING:**

**Process:**
1. **Receipt and Documentation:**
   - Complaint log
   - Product and batch information
   - Customer details

2. **Evaluation:**
   - Classify by severity
   - Determine if investigation needed
   - Immediate actions if safety concern

3. **Investigation:**
   - Review batch records
   - Check retained samples
   - Assess other batches
   - Root cause analysis

4. **Response:**
   - Communicate with customer
   - Corrective actions
   - Regulatory reporting if required

5. **Trending:**
   - Identify patterns
   - Preventive actions

**PRODUCT QUALITY REVIEW (PQR):**

**Annual Product Review:**
- Required by regulations
- Comprehensive review of:
  * Raw materials
  * Critical in-process controls
  * Finished product results
  * Deviations
  * Changes
  * Stability results
  * Returns and complaints
  * Recalls
  * Process capability

**Objectives:**
- Verify process consistency
- Identify trends
- Determine need for changes
- Assess product quality

**SUPPLIER QUALITY MANAGEMENT:**

**Supplier Qualification:**
- Quality agreement
- Audit of supplier
- Evaluation of quality system
- Approved supplier list

**Incoming Material Control:**
- Certificate of Analysis (CoA) review
- Identity testing (minimum)
- Full testing per specifications
- Quarantine until approved

**Supplier Performance Monitoring:**
- On-time delivery
- Quality of materials
- CoA accuracy
- Deviation frequency
- Periodic re-qualification

**REGULATORY COMPLIANCE:**

**Inspection Readiness:**
- Mock inspections
- Document review
- Personnel training
- Facility maintenance
- Corrective action completion

**Inspection Management:**
- Opening meeting
- Document requests
- Facility tour
- Interviews
- Closing meeting
- Observations (Form 483)

**Post-Inspection:**
- Response to observations
- Corrective actions
- Preventive actions
- Follow-up inspections

**QUALITY CULTURE:**

**Elements:**
- Management commitment
- Employee empowerment
- Open communication
- Continuous learning
- Accountability
- Patient focus

**Quality Metrics:**
- Right-first-time rate
- Deviation rate
- CAPA effectiveness
- Batch release time
- Customer satisfaction
- Inspection outcomes

**Training Program:**
- GMP training for all personnel
- Job-specific training
- Refresher training
- Training effectiveness assessment
- Documentation of training

**DATA INTEGRITY:**

**ALCOA+ Principles:**
- **Attributable:** Who performed action
- **Legible:** Readable
- **Contemporaneous:** Recorded when performed
- **Original:** First recording
- **Accurate:** Correct and complete
- **Complete:** All data included
- **Consistent:** Chronological order
- **Enduring:** Permanent record
- **Available:** Accessible for review

**Electronic Records:**
- 21 CFR Part 11 compliance
- Audit trails
- Electronic signatures
- System validation
- Access controls

**RISK MANAGEMENT:**

**Quality Risk Management (ICH Q9):**
- Risk assessment
- Risk control
- Risk communication
- Risk review

**Tools:**
- FMEA
- HACCP
- Risk ranking matrices
- Preliminary hazard analysis

Quality assurance and compliance are fundamental to pharmaceutical manufacturing, ensuring product quality, patient safety, and regulatory compliance through systematic processes and continuous improvement.''',
                    'order': 3,
                    'duration_minutes': 35
                }
            ]
            
            for lesson_data in lessons_data:
                Lesson.objects.create(module=module4, **lesson_data)
            
            self.stdout.write(self.style.SUCCESS(f'Created {len(lessons_data)} lessons for {module4.title}'))


        # Create lessons for Module 5: Pharmaceutical Analysis Techniques
        module5.lessons.all().delete()
        if True:
            lessons_data = [
                {
                    'title': 'Chromatography Techniques in Drug Analysis',
                    'content': '''Chromatography is the primary analytical technique for separating, identifying, and quantifying drug components. It's essential for quality control, drug development, and regulatory compliance.

**CHROMATOGRAPHY PRINCIPLES:**

**Basic Concept:**
- Separation based on differential distribution between mobile and stationary phases
- Components with different affinities separate as they move through the system

**Key Terms:**
- **Mobile Phase:** Liquid or gas that moves through the system
- **Stationary Phase:** Fixed phase that interacts with analytes
- **Retention Time (Rt):** Time for compound to elute
- **Resolution (Rs):** Degree of separation between peaks
- **Selectivity (α):** Relative retention of two compounds
- **Efficiency (N):** Number of theoretical plates

**HIGH-PERFORMANCE LIQUID CHROMATOGRAPHY (HPLC):**

**Principle:**
- Liquid mobile phase under high pressure
- Separation based on polarity, size, or charge
- Most widely used in pharmaceutical analysis

**Components:**
1. **Pump:** Delivers mobile phase at constant flow (0.1-2 mL/min)
2. **Injector:** Introduces sample (5-100 μL)
3. **Column:** Contains stationary phase (10-30 cm length)
4. **Detector:** Monitors eluent
5. **Data System:** Records and processes chromatograms

**HPLC Modes:**

**Reverse Phase (RP-HPLC):**
- Most common (>80% of applications)
- Stationary phase: Nonpolar (C18, C8)
- Mobile phase: Polar (water/methanol/acetonitrile)
- Separates: Nonpolar to moderately polar compounds
- Applications: Most drugs, impurities, degradation products

**Normal Phase:**
- Stationary phase: Polar (silica)
- Mobile phase: Nonpolar (hexane/chloroform)
- Separates: Very nonpolar compounds
- Less common in pharmaceuticals

**Ion Exchange:**
- Stationary phase: Charged groups
- Separates: Ionic compounds
- Applications: Amino acids, proteins, nucleotides

**Size Exclusion:**
- Separates by molecular size
- Applications: Proteins, polymers, molecular weight determination

**Detectors:**

**UV-Visible:**
- Most common
- Detects compounds with chromophores
- Wavelengths: 190-800 nm
- Sensitivity: ng-μg range

**Fluorescence:**
- Higher sensitivity than UV
- Requires fluorescent compounds
- Applications: Trace analysis

**Refractive Index (RI):**
- Universal detector
- Less sensitive
- Applications: Sugars, polymers

**Mass Spectrometry (MS):**
- Most powerful
- Provides molecular weight and structure
- LC-MS/MS for trace analysis

**GAS CHROMATOGRAPHY (GC):**

**Principle:**
- Gas mobile phase (helium, nitrogen)
- High temperature (50-350°C)
- Separates volatile compounds

**Applications:**
- Residual solvents
- Volatile impurities
- Fatty acid analysis
- Essential oils

**Detectors:**
- **FID (Flame Ionization):** Universal for organic compounds
- **TCD (Thermal Conductivity):** Universal, less sensitive
- **ECD (Electron Capture):** Halogenated compounds
- **MS:** Structure identification

**THIN LAYER CHROMATOGRAPHY (TLC):**

**Principle:**
- Stationary phase on glass/aluminum plate
- Mobile phase moves by capillary action
- Visual detection

**Applications:**
- Identity testing
- Purity assessment
- Reaction monitoring
- Screening

**Advantages:**
- Simple, inexpensive
- Multiple samples simultaneously
- No sample preparation

**Rf Value:**
- Rf = Distance traveled by compound / Distance traveled by solvent
- Characteristic for each compound under specific conditions

**METHOD DEVELOPMENT:**

**Steps:**
1. **Define Objective:**
   - Assay, impurity testing, stability
   - Required sensitivity and selectivity

2. **Select Chromatographic Mode:**
   - Based on compound properties
   - RP-HPLC for most drugs

3. **Optimize Separation:**
   - **Column:** Length, particle size, stationary phase
   - **Mobile Phase:** Composition, pH, additives
   - **Flow Rate:** 0.5-1.5 mL/min typical
   - **Temperature:** 25-40°C typical
   - **Detection:** Wavelength, detector type

4. **Validate Method:**
   - Specificity, linearity, accuracy, precision
   - LOD, LOQ, robustness
   - System suitability criteria

**SYSTEM SUITABILITY:**

**Parameters:**
- **Resolution (Rs):** >2.0 between critical pairs
- **Tailing Factor:** <2.0
- **Theoretical Plates (N):** >2000
- **Relative Standard Deviation (RSD):** <2.0% for replicate injections
- **Capacity Factor (k'):** 2-10

**Purpose:**
- Verify system performance before analysis
- Ensure reliable results
- Required by regulations

**QUANTITATIVE ANALYSIS:**

**Calibration Methods:**

**External Standard:**
- Prepare standards at known concentrations
- Plot peak area vs. concentration
- Calculate sample concentration from curve
- Most common method

**Internal Standard:**
- Add known amount of different compound to all samples
- Ratio of analyte/internal standard
- Compensates for injection variability
- More accurate

**Standard Addition:**
- Add known amounts of analyte to sample
- Used when matrix effects present
- More time-consuming

**Calculations:**
- Concentration = (Peak Area × Dilution Factor) / (Slope × Weight)
- Purity = (Analyte Area / Total Area) × 100%
- Assay = (Found Amount / Label Claim) × 100%

**TROUBLESHOOTING:**

**Common Problems:**

**Poor Peak Shape:**
- Causes: Column degradation, wrong pH, overload
- Solutions: Replace column, adjust pH, reduce injection volume

**Poor Resolution:**
- Causes: Wrong mobile phase, column choice
- Solutions: Optimize mobile phase composition, try different column

**Baseline Drift:**
- Causes: Temperature fluctuation, mobile phase mixing
- Solutions: Control temperature, pre-mix mobile phase

**Retention Time Shift:**
- Causes: Mobile phase composition change, column aging
- Solutions: Check mobile phase preparation, replace column

**ADVANCED TECHNIQUES:**

**UHPLC (Ultra-High Performance LC):**
- Sub-2 μm particles
- Higher pressure (up to 15,000 psi)
- Faster analysis, better resolution
- Lower solvent consumption

**2D Chromatography:**
- Two separation mechanisms
- Higher peak capacity
- Complex sample analysis

**Chiral Chromatography:**
- Separates enantiomers
- Chiral stationary phases
- Critical for drug development

**REGULATORY REQUIREMENTS:**

**USP/Ph.Eur. Methods:**
- Compendial methods
- Must be validated if modified
- System suitability required

**ICH Guidelines:**
- Q2(R1): Analytical validation
- Q3A/B: Impurities
- Q1A/B: Stability testing

**Documentation:**
- Method development report
- Validation protocol and report
- Standard operating procedures
- Batch analysis records
- Chromatograms and integration

Chromatography is indispensable in pharmaceutical analysis, providing accurate, precise, and reliable results for quality control and regulatory compliance.''',
                    'order': 1,
                    'duration_minutes': 40
                },
                {
                    'title': 'Spectroscopic Methods',
                    'content': '''Spectroscopy involves the interaction of electromagnetic radiation with matter. These techniques are fundamental for drug identification, quantification, and structural elucidation.

**UV-VISIBLE SPECTROSCOPY:**

**Principle:**
- Absorption of UV (200-400 nm) or visible (400-800 nm) light
- Electronic transitions in molecules
- Beer-Lambert Law: A = εbc
  * A = Absorbance
  * ε = Molar absorptivity
  * b = Path length (cm)
  * c = Concentration (mol/L)

**Chromophores:**
- Functional groups that absorb UV-Vis light
- Examples:
  * Aromatic rings (benzene: 254 nm)
  * Conjugated systems
  * Carbonyl groups
  * Nitro groups

**Applications:**
- **Quantitative Analysis:**
  * Drug assay
  * Dissolution testing
  * Content uniformity
- **Qualitative Analysis:**
  * Identity testing
  * Purity assessment

**Instrumentation:**
- Light source (deuterium, tungsten lamps)
- Monochromator (selects wavelength)
- Sample cell (quartz cuvette)
- Detector (photomultiplier tube)

**Method Development:**
1. Select appropriate wavelength (λmax)
2. Prepare standard solutions
3. Construct calibration curve
4. Validate linearity, accuracy, precision
5. Determine LOD and LOQ

**Advantages:**
- Simple, rapid, inexpensive
- Non-destructive
- Minimal sample preparation

**Limitations:**
- Requires chromophore
- Limited selectivity
- Matrix interference possible

**INFRARED (IR) SPECTROSCOPY:**

**Principle:**
- Absorption of IR radiation (4000-400 cm⁻¹)
- Molecular vibrations (stretching, bending)
- Each functional group has characteristic absorption

**Characteristic Peaks:**
- **O-H stretch:** 3200-3600 cm⁻¹ (broad)
- **N-H stretch:** 3300-3500 cm⁻¹
- **C-H stretch:** 2850-3000 cm⁻¹
- **C=O stretch:** 1650-1750 cm⁻¹ (strong)
- **C=C stretch:** 1600-1680 cm⁻¹
- **C-O stretch:** 1000-1300 cm⁻¹

**Applications:**
- **Identity Testing:** Fingerprint region (1500-400 cm⁻¹)
- **Functional Group Identification**
- **Polymorphism Detection**
- **Purity Assessment**

**Techniques:**
- **Transmission:** KBr pellet, Nujol mull
- **ATR (Attenuated Total Reflectance):** Direct analysis, no sample prep
- **FTIR (Fourier Transform):** Faster, more sensitive

**Interpretation:**
1. Identify functional groups
2. Compare with reference spectrum
3. Calculate similarity index
4. Acceptance criteria: >0.99 correlation

**NUCLEAR MAGNETIC RESONANCE (NMR) SPECTROSCOPY:**

**Principle:**
- Nuclei with odd mass/atomic number have magnetic moment
- Absorb radiofrequency radiation in magnetic field
- Provides structural information

**Common Nuclei:**
- **¹H-NMR:** Hydrogen atoms (most common)
- **¹³C-NMR:** Carbon atoms
- **¹⁹F-NMR:** Fluorine atoms
- **³¹P-NMR:** Phosphorus atoms

**Key Concepts:**

**Chemical Shift (δ):**
- Position of signal (ppm)
- Indicates electronic environment
- Reference: TMS (tetramethylsilane) = 0 ppm

**Typical Ranges (¹H-NMR):**
- Aromatic H: 6-8 ppm
- Alkene H: 4.5-6 ppm
- O-CH: 3-4 ppm
- Alkyl H: 0.5-3 ppm

**Splitting Patterns:**
- **Singlet (s):** No neighboring H
- **Doublet (d):** 1 neighboring H
- **Triplet (t):** 2 neighboring H
- **Quartet (q):** 3 neighboring H
- **Multiplet (m):** Complex splitting

**Integration:**
- Area under peak
- Proportional to number of H atoms

**Applications:**
- **Structure Elucidation:** Unknown compounds
- **Identity Confirmation:** Compare with reference
- **Purity Assessment:** Detect impurities
- **Quantitative Analysis:** qNMR (no calibration needed)

**Advantages:**
- Detailed structural information
- Non-destructive
- Quantitative without standards

**Limitations:**
- Expensive equipment
- Requires expertise
- Time-consuming

**MASS SPECTROMETRY (MS):**

**Principle:**
- Ionization of molecules
- Separation by mass-to-charge ratio (m/z)
- Detection of ions

**Ionization Methods:**

**Electron Ionization (EI):**
- High energy (70 eV)
- Extensive fragmentation
- Structural information
- Used with GC-MS

**Electrospray Ionization (ESI):**
- Soft ionization
- Minimal fragmentation
- Molecular ion [M+H]⁺ or [M-H]⁻
- Used with LC-MS

**APCI (Atmospheric Pressure Chemical Ionization):**
- Medium energy
- Less polar compounds
- Used with LC-MS

**MALDI (Matrix-Assisted Laser Desorption):**
- Large molecules (proteins, polymers)
- Soft ionization

**Mass Analyzers:**

**Quadrupole:**
- Most common
- Unit resolution
- Fast scanning
- Relatively inexpensive

**Time-of-Flight (TOF):**
- High resolution
- Accurate mass measurement
- Wide mass range

**Ion Trap:**
- MSⁿ capability
- Structural elucidation

**Orbitrap:**
- Very high resolution
- Accurate mass (<1 ppm)
- Expensive

**Applications:**
- **Molecular Weight Determination**
- **Structure Elucidation:** Fragmentation patterns
- **Impurity Identification**
- **Quantitative Analysis:** LC-MS/MS (very sensitive)
- **Protein Characterization**

**Tandem MS (MS/MS):**
- Two mass analyzers in series
- Select precursor ion → fragment → analyze fragments
- High selectivity and sensitivity
- Quantification in complex matrices

**ATOMIC ABSORPTION SPECTROSCOPY (AAS):**

**Principle:**
- Absorption of light by free atoms
- Specific wavelengths for each element
- Quantitative elemental analysis

**Applications:**
- **Heavy Metal Analysis:** Pb, Cd, Hg, As
- **Elemental Impurities:** ICH Q3D
- **Catalyst Residues:** Pd, Pt
- **Nutritional Elements:** Ca, Mg, Fe, Zn

**Techniques:**
- **Flame AAS:** Most common, ppm levels
- **Graphite Furnace AAS:** More sensitive, ppb levels
- **Hydride Generation:** As, Se, Sb
- **Cold Vapor:** Mercury

**ICP-MS (Inductively Coupled Plasma-Mass Spectrometry):**
- More sensitive than AAS
- Multi-element analysis
- ppb to ppt levels
- Preferred for elemental impurities

**FLUORESCENCE SPECTROSCOPY:**

**Principle:**
- Excitation by UV-Vis light
- Emission at longer wavelength
- Very sensitive (pg-ng levels)

**Applications:**
- **Trace Analysis:** Vitamins, hormones
- **Biological Samples:** Proteins, DNA
- **Drug Monitoring:** Therapeutic drug monitoring

**Advantages:**
- High sensitivity
- High selectivity
- Wide linear range

**RAMAN SPECTROSCOPY:**

**Principle:**
- Inelastic scattering of light
- Molecular vibrations (like IR)
- Complementary to IR

**Applications:**
- **Non-Destructive Testing:** Through packaging
- **Polymorphism:** Crystal form identification
- **Counterfeit Detection**
- **Process Monitoring:** Real-time analysis

**Advantages:**
- No sample preparation
- Water doesn't interfere
- Through glass/plastic

**METHOD SELECTION:**

**Factors to Consider:**
- Analyte properties
- Required sensitivity
- Sample matrix
- Available equipment
- Cost and time
- Regulatory requirements

**Typical Applications:**
- **Identity:** IR, NMR, MS
- **Assay:** UV-Vis, HPLC-UV
- **Impurities:** HPLC-UV/MS, GC-MS
- **Structure:** NMR, MS
- **Elements:** AAS, ICP-MS

Spectroscopic methods provide complementary information for comprehensive pharmaceutical analysis, from routine quality control to advanced research applications.''',
                    'order': 2,
                    'duration_minutes': 40
                },
                {
                    'title': 'Quality Control Testing and Validation',
                    'content': '''Quality control testing ensures pharmaceutical products meet specifications for identity, strength, quality, and purity. Analytical method validation demonstrates that methods are suitable for their intended purpose.

**QUALITY CONTROL TESTING:**

**Compendial Testing (USP/Ph.Eur.):**

**Identity Tests:**
- Confirm the drug substance/product is what it claims to be
- Methods:
  * IR spectroscopy (most common)
  * UV spectroscopy
  * Chemical reactions (color tests)
  * Chromatographic retention time
  * Melting point
- Acceptance: Match reference standard

**Assay (Potency):**
- Quantify active ingredient
- Methods:
  * HPLC (most common)
  * Titration
  * UV spectroscopy
- Acceptance: 95.0-105.0% of label claim (typical)

**Impurities:**
- **Related Substances:** Degradation products, synthesis impurities
- **Residual Solvents:** ICH Q3C limits
- **Heavy Metals:** ICH Q3D limits
- **Elemental Impurities:** ICP-MS
- Limits:
  * Identification threshold: 0.10%
  * Qualification threshold: 0.15%
  * Total impurities: <2.0%

**Dissolution:**
- Rate and extent of drug release
- Apparatus: USP I (basket), II (paddle), III (reciprocating cylinder), IV (flow-through)
- Conditions: Medium, volume, temperature (37°C), rotation speed
- Acceptance: Q value (e.g., Q=80% in 30 min)

**Content Uniformity:**
- Dose-to-dose consistency
- Test 10 units (tablets/capsules)
- Acceptance: 85-115% of label claim, RSD <6%

**Dissolution Profile:**
- Multiple time points
- Compare test vs. reference
- f2 similarity factor: 50-100 (similar)

**Physical Tests:**

**Appearance:**
- Color, clarity, particulate matter
- Visual inspection
- Acceptance: Conforms to description

**pH:**
- Important for stability and bioavailability
- pH meter or indicator paper
- Acceptance: Within specified range

**Osmolality:**
- Parenteral products
- Osmometer
- Acceptance: 280-310 mOsm/kg (isotonic)

**Particulate Matter:**
- Parenteral products
- Light obscuration or microscopy
- Limits: ≥10 μm: <6000/container, ≥25 μm: <600/container

**Sterility:**
- Parenteral, ophthalmic products
- Direct inoculation or membrane filtration
- 14-day incubation
- Acceptance: No growth

**Bacterial Endotoxins (Pyrogens):**
- Parenteral products
- LAL (Limulus Amebocyte Lysate) test
- Limit: <0.5 EU/mL (typical)

**Microbial Limits:**
- Non-sterile products
- Total aerobic count, yeast/mold count
- Absence of specific pathogens (E. coli, Salmonella, S. aureus, P. aeruginosa)

**Tablet/Capsule Tests:**

**Weight Variation:**
- Weigh 20 units
- Acceptance: ±7.5% for >250 mg, ±10% for <250 mg

**Hardness:**
- Crushing strength
- Typical: 4-10 kp (kiloponds)
- Ensures integrity during handling

**Friability:**
- Resistance to abrasion
- 100 revolutions in friabilator
- Acceptance: <1.0% weight loss

**Disintegration:**
- Time to break apart
- Apparatus: USP disintegration tester
- Acceptance: <30 min (uncoated tablets), <60 min (coated tablets)

**ANALYTICAL METHOD VALIDATION:**

**ICH Q2(R1) Parameters:**

**1. Specificity (Selectivity):**
- Ability to measure analyte in presence of interferences
- Demonstrate:
  * Separation from impurities, degradation products
  * No interference from excipients
  * Peak purity (PDA detector)
- Forced degradation studies:
  * Acid (0.1N HCl, 60°C, 2h)
  * Base (0.1N NaOH, 60°C, 2h)
  * Oxidation (3% H₂O₂, RT, 2h)
  * Heat (60°C, 7 days)
  * Light (ICH Q1B conditions)

**2. Linearity:**
- Proportional response over concentration range
- Minimum 5 concentrations
- Range: 80-120% of target concentration (assay)
- Range: LOQ to 120% of specification (impurities)
- Acceptance:
  * Correlation coefficient (r): ≥0.999
  * Y-intercept: Close to zero
  * Residuals: Randomly distributed

**3. Range:**
- Interval between upper and lower concentrations
- Demonstrated linearity, accuracy, precision
- Typical ranges:
  * Assay: 80-120%
  * Content uniformity: 70-130%
  * Dissolution: ±20% of specified range
  * Impurities: Reporting level to 120% of specification

**4. Accuracy (Recovery):**
- Closeness to true value
- Spiking studies at 3 levels (80%, 100%, 120%)
- Triplicate at each level
- Acceptance: 98-102% recovery (assay), 90-110% (impurities)

**5. Precision:**

**Repeatability (Intra-day):**
- Same analyst, same day
- 6 determinations at 100%
- Acceptance: RSD ≤2.0% (assay), ≤15% (impurities)

**Intermediate Precision (Inter-day):**
- Different days, analysts, equipment
- 6 determinations
- Acceptance: RSD ≤3.0%

**Reproducibility:**
- Different laboratories
- Required for standardization of methods

**6. Detection Limit (LOD):**
- Lowest concentration detected
- Signal-to-noise ratio: 3:1
- Calculation: LOD = 3.3 × (SD of response / Slope)

**7. Quantitation Limit (LOQ):**
- Lowest concentration quantified with precision and accuracy
- Signal-to-noise ratio: 10:1
- Calculation: LOQ = 10 × (SD of response / Slope)
- Verify: 6 determinations at LOQ, RSD ≤10%

**8. Robustness:**
- Capacity to remain unaffected by small variations
- Deliberate variations:
  * Mobile phase composition (±2%)
  * pH (±0.2 units)
  * Flow rate (±10%)
  * Column temperature (±5°C)
  * Wavelength (±2 nm)
- Acceptance: Results within acceptance criteria

**SYSTEM SUITABILITY:**

**Purpose:**
- Verify system performance before sample analysis
- Ensure method is working properly

**Parameters:**
- **Resolution (Rs):** ≥2.0 between critical pairs
- **Tailing Factor (T):** ≤2.0
- **Theoretical Plates (N):** ≥2000
- **Repeatability:** RSD ≤2.0% for 5-6 injections
- **Capacity Factor (k'):** 2-10

**Frequency:**
- Before each analytical run
- After maintenance
- If system performance questioned

**STABILITY-INDICATING METHODS:**

**Requirements:**
- Separate degradation products from active ingredient
- Quantify degradation products
- Demonstrate specificity through forced degradation

**Forced Degradation Conditions:**
- Acid: 0.1-1N HCl, 60-80°C, until 10-30% degradation
- Base: 0.1-1N NaOH, 60-80°C, until 10-30% degradation
- Oxidation: 3-30% H₂O₂, RT-40°C
- Thermal: 60-80°C, dry heat
- Photolytic: ICH Q1B (1.2 million lux hours visible, 200 Wh/m² UV)

**Acceptance:**
- All degradation products separated
- Mass balance: 95-105%
- Peak purity demonstrated

**METHOD TRANSFER:**

**Purpose:**
- Transfer validated method to another laboratory

**Process:**
1. Transfer protocol
2. Training of receiving lab
3. Comparative testing
4. Statistical evaluation
5. Transfer report

**Acceptance:**
- Results equivalent between labs
- System suitability met
- Precision and accuracy acceptable

**REFERENCE STANDARDS:**

**Types:**
- **Primary Standards:** Highest purity, characterized
- **Secondary Standards:** Qualified against primary
- **Working Standards:** Daily use

**Qualification:**
- Certificate of Analysis
- Identity (IR, NMR, MS)
- Purity (HPLC, titration)
- Water content (Karl Fischer)
- Residual solvents (GC)

**Storage:**
- Controlled temperature
- Desiccated if hygroscopic
- Protected from light
- Retest/expiry date

**OUT-OF-SPECIFICATION (OOS) RESULTS:**

**Investigation:**
1. **Phase I - Laboratory Investigation:**
   - Check calculations
   - Review raw data
   - Inspect equipment
   - Verify reagents and standards
   - Repeat analysis if error found

2. **Phase II - Full Investigation:**
   - If no laboratory error found
   - Review batch records
   - Investigate manufacturing
   - Assess other batches
   - Root cause analysis

**Outcomes:**
- Laboratory error: Invalidate result, repeat test
- No error found: Result stands, investigate further
- Manufacturing issue: Batch may be rejected

**Documentation:**
- Investigation report
- Root cause
- Corrective actions
- Preventive actions
- Regulatory notification if needed

Quality control testing and method validation ensure pharmaceutical products are safe, effective, and of high quality, meeting regulatory requirements and protecting patient health.''',
                    'order': 3,
                    'duration_minutes': 45
                }
            ]
            
            for lesson_data in lessons_data:
                Lesson.objects.create(module=module5, **lesson_data)
            
            self.stdout.write(self.style.SUCCESS(f'Created {len(lessons_data)} lessons for {module5.title}'))


        # Create lessons for Module 6: Clinical Pharmacology Essentials
        module6.lessons.all().delete()
        if True:
            lessons_data = [
                {
                    'title': 'Clinical Pharmacokinetics and Therapeutic Drug Monitoring',
                    'content': '''Clinical pharmacokinetics applies pharmacokinetic principles to optimize drug therapy in individual patients. Therapeutic drug monitoring (TDM) ensures drug concentrations remain within the therapeutic range.

**CLINICAL PHARMACOKINETICS:**

**Individualized Dosing:**
- Patient-specific factors affect drug disposition
- Goal: Achieve target concentration for optimal efficacy and safety

**Patient Factors:**
- Age (pediatric, geriatric)
- Weight and body composition
- Organ function (renal, hepatic)
- Disease states
- Genetic polymorphisms
- Drug interactions
- Pregnancy and lactation

**THERAPEUTIC DRUG MONITORING (TDM):**

**Indications for TDM:**
1. Narrow therapeutic index
2. Significant pharmacokinetic variability
3. Concentration-effect relationship established
4. Analytical method available
5. Therapeutic failure or toxicity suspected

**Drugs Commonly Monitored:**
- **Antibiotics:** Aminoglycosides, vancomycin
- **Anticonvulsants:** Phenytoin, carbamazepine, valproic acid
- **Immunosuppressants:** Cyclosporine, tacrolimus, sirolimus
- **Cardiovascular:** Digoxin, procainamide
- **Psychiatric:** Lithium
- **Antineoplastic:** Methotrexate

**Sampling Considerations:**
- **Trough Level:** Just before next dose (most common)
- **Peak Level:** 30-60 min after dose (aminoglycosides)
- **Steady State:** After 4-5 half-lives
- **Timing:** Critical for interpretation

**DOSAGE ADJUSTMENT:**

**Renal Impairment:**
- Estimate GFR using Cockcroft-Gault or MDRD equation
- Adjust dose or interval for renally eliminated drugs
- Examples: Aminoglycosides, vancomycin, digoxin

**Hepatic Impairment:**
- Child-Pugh score assessment
- Reduce dose for hepatically metabolized drugs
- Examples: Benzodiazepines, opioids, warfarin

**Obesity:**
- Use ideal body weight (IBW) or adjusted body weight (ABW)
- Drug-specific considerations
- Lipophilic drugs: Use total body weight
- Hydrophilic drugs: Use IBW

**Pediatrics:**
- Weight-based dosing (mg/kg)
- BSA-based dosing (mg/m²)
- Developmental changes in pharmacokinetics
- Neonates: Immature metabolism and excretion

**Geriatrics:**
- Decreased renal function
- Altered body composition
- Polypharmacy
- Start low, go slow

**PHARMACOKINETIC CALCULATIONS:**

**Loading Dose:**
- LD = Vd × Css × (S × F)
- Rapidly achieve therapeutic concentration
- Used for drugs with long half-life

**Maintenance Dose:**
- MD = CL × Css × τ / (S × F)
- Maintain steady-state concentration
- τ = dosing interval

**Clearance:**
- CL = (S × F × Dose) / AUC
- Volume cleared per unit time
- Determines maintenance dose

**Volume of Distribution:**
- Vd = Dose / C₀
- Theoretical volume
- Determines loading dose

**Half-Life:**
- t½ = 0.693 × Vd / CL
- Time for 50% decrease
- Determines dosing interval

**POPULATION PHARMACOKINETICS:**
- Uses data from many patients
- Identifies covariates affecting PK
- Bayesian forecasting
- Software: NONMEM, Monolix

**CLINICAL APPLICATIONS:**

**Aminoglycosides:**
- Concentration-dependent killing
- Target peak: 20-30 μg/mL (gentamicin)
- Target trough: <2 μg/mL
- Extended-interval dosing common

**Vancomycin:**
- Time-dependent killing
- Target trough: 15-20 μg/mL (serious infections)
- AUC/MIC >400 for efficacy
- Nephrotoxicity risk with high troughs

**Phenytoin:**
- Non-linear kinetics (Michaelis-Menten)
- Target: 10-20 μg/mL (total), 1-2 μg/mL (free)
- Small dose changes cause large concentration changes
- Highly protein-bound (adjust for hypoalbuminemia)

**Digoxin:**
- Narrow therapeutic index
- Target: 0.5-2.0 ng/mL
- Renal elimination
- Toxicity: Arrhythmias, GI symptoms

**Lithium:**
- Narrow therapeutic index
- Target: 0.6-1.2 mEq/L
- Renal elimination
- Toxicity: Tremor, confusion, seizures

Understanding clinical pharmacokinetics enables personalized medicine, optimizing drug therapy for individual patients while minimizing adverse effects.''',
                    'order': 1,
                    'duration_minutes': 30
                },
                {
                    'title': 'Drug Therapy in Special Populations',
                    'content': '''Special populations require modified drug therapy due to altered pharmacokinetics, pharmacodynamics, or increased vulnerability. Understanding these differences is essential for safe and effective treatment.

**PEDIATRIC PHARMACOTHERAPY:**

**Age Classifications:**
- Preterm neonates: <37 weeks gestation
- Term neonates: 0-28 days
- Infants: 1-12 months
- Children: 1-12 years
- Adolescents: 12-18 years

**Pharmacokinetic Differences:**

**Absorption:**
- Higher gastric pH (less acid degradation)
- Slower gastric emptying
- Thinner skin (increased topical absorption)
- Larger surface area to weight ratio

**Distribution:**
- Higher total body water (70-80% vs. 60% in adults)
- Lower fat content
- Lower protein binding (less albumin)
- Immature blood-brain barrier

**Metabolism:**
- Phase I reactions immature at birth
- Phase II reactions develop faster
- CYP3A7 predominant in neonates
- Adult pattern by 6-12 months

**Excretion:**
- Reduced GFR in neonates (30-40% of adult)
- Adult values by 6-12 months
- Immature tubular secretion

**Dosing Considerations:**
- Weight-based: mg/kg
- BSA-based: mg/m² (more accurate for some drugs)
- Age-appropriate formulations
- Avoid extrapolation from adult doses

**Special Concerns:**
- Off-label use common (50-90% in neonates)
- Limited pediatric studies
- Excipient toxicity (benzyl alcohol, propylene glycol)
- Medication errors (10-fold errors common)

**GERIATRIC PHARMACOTHERAPY:**

**Physiological Changes:**

**Pharmacokinetic:**
- **Absorption:** Decreased gastric acid, motility (minor impact)
- **Distribution:**
  * Decreased lean body mass
  * Increased body fat (lipophilic drugs accumulate)
  * Decreased total body water
  * Decreased albumin (increased free drug)
- **Metabolism:**
  * Decreased liver mass and blood flow
  * Reduced Phase I metabolism
  * Phase II relatively preserved
- **Excretion:**
  * Decreased GFR (1 mL/min/year after age 40)
  * Reduced tubular secretion
  * Creatinine may be normal despite reduced GFR

**Pharmacodynamic:**
- Increased sensitivity to CNS drugs
- Altered receptor sensitivity
- Impaired homeostatic mechanisms
- Increased risk of adverse effects

**Geriatric Syndromes:**
- Falls (sedatives, antihypertensives)
- Cognitive impairment (anticholinergics)
- Urinary incontinence (diuretics, α-blockers)
- Constipation (opioids, anticholinergics)

**Polypharmacy:**
- Average 5-9 medications
- Increased drug interactions
- Medication cascade (treating side effects)
- Non-adherence

**Beers Criteria:**
- Potentially inappropriate medications in elderly
- Examples:
  * Benzodiazepines (falls, cognitive impairment)
  * Anticholinergics (confusion, urinary retention)
  * NSAIDs (GI bleeding, renal impairment)
  * First-generation antihistamines (sedation)

**Prescribing Principles:**
- Start low, go slow
- Simplify regimen
- Review medications regularly
- Deprescribing when appropriate
- Consider non-pharmacological options

**PREGNANCY:**

**Physiological Changes:**

**Pharmacokinetic:**
- **Absorption:** Nausea/vomiting, delayed gastric emptying
- **Distribution:**
  * Increased plasma volume (40-50%)
  * Decreased albumin concentration
  * Increased body fat
- **Metabolism:**
  * Increased CYP3A4, CYP2D6, CYP2C9
  * Decreased CYP1A2, CYP2C19
- **Excretion:**
  * Increased GFR (50%)
  * Increased renal clearance

**Result:** Often need higher doses or more frequent dosing

**FDA Pregnancy Categories (Historical):**
- A: Controlled studies show no risk
- B: No evidence of risk in humans
- C: Risk cannot be ruled out
- D: Positive evidence of risk
- X: Contraindicated

**New Labeling (2015):**
- Pregnancy (including labor and delivery)
- Lactation
- Females and males of reproductive potential
- Narrative format with data

**Teratogenic Drugs (Avoid):**
- ACE inhibitors/ARBs (renal agenesis)
- Warfarin (fetal warfarin syndrome)
- Isotretinoin (craniofacial, cardiac defects)
- Valproic acid (neural tube defects)
- Thalidomide (limb defects)
- Methotrexate (multiple defects)

**Safe Drugs:**
- Acetaminophen (analgesic)
- Penicillins, cephalosporins (antibiotics)
- Insulin (diabetes)
- Methyldopa, labetalol (hypertension)
- Levothyroxine (hypothyroidism)

**LACTATION:**

**Drug Transfer to Milk:**
- Passive diffusion
- Factors:
  * Lipid solubility (lipophilic drugs transfer more)
  * Protein binding (unbound drug transfers)
  * Molecular weight (<200 Da transfer easily)
  * Milk/plasma pH gradient (weak bases concentrate)

**Milk/Plasma Ratio:**
- M/P <1: Lower concentration in milk
- M/P >1: Higher concentration in milk

**Infant Exposure:**
- Relative Infant Dose (RID) = (Dose via milk / Maternal dose) × 100
- RID <10%: Generally acceptable
- RID >25%: Concern

**Contraindicated Drugs:**
- Cytotoxic agents
- Radioactive compounds
- Drugs of abuse
- Some psychiatric medications (lithium)

**Compatible Drugs:**
- Most antibiotics
- Acetaminophen, ibuprofen
- Most antihypertensives
- Insulin

**RENAL IMPAIRMENT:**

**Classification (GFR):**
- Normal: >90 mL/min
- Mild (Stage 2): 60-89
- Moderate (Stage 3): 30-59
- Severe (Stage 4): 15-29
- End-stage (Stage 5): <15 or dialysis

**Dosing Adjustments:**
- Reduce dose
- Extend interval
- Both

**Drugs Requiring Adjustment:**
- Renally eliminated drugs
- Active metabolites eliminated renally
- Narrow therapeutic index

**Examples:**
- Aminoglycosides: Extend interval
- Vancomycin: Reduce dose and extend interval
- Digoxin: Reduce dose
- Enoxaparin: Reduce dose

**Dialysis Considerations:**
- Hemodialysis removes small, water-soluble, low protein-bound drugs
- Supplement dose after dialysis if significantly removed
- Peritoneal dialysis: Minimal drug removal

**HEPATIC IMPAIRMENT:**

**Classification:**
- Child-Pugh score (A, B, C)
- Based on: Bilirubin, albumin, PT/INR, ascites, encephalopathy

**Dosing Adjustments:**
- Reduce dose for hepatically metabolized drugs
- No formula available (unlike renal)
- Clinical judgment required

**Drugs Requiring Caution:**
- High hepatic extraction (>70%): Propranolol, morphine
- Narrow therapeutic index: Warfarin, phenytoin
- Hepatotoxic drugs: Avoid if possible

**OBESITY:**

**Pharmacokinetic Changes:**
- Increased Vd for lipophilic drugs
- Altered protein binding
- Variable effects on metabolism
- Increased cardiac output

**Dosing Strategies:**
- Total body weight (TBW)
- Ideal body weight (IBW)
- Adjusted body weight (ABW) = IBW + 0.4(TBW - IBW)
- Drug-specific recommendations

**Examples:**
- Aminoglycosides: ABW
- Vancomycin: TBW
- Enoxaparin: TBW (max 150 kg)

**CRITICAL ILLNESS:**

**Pharmacokinetic Changes:**
- Altered absorption (edema, decreased perfusion)
- Increased Vd (fluid resuscitation, capillary leak)
- Altered protein binding (hypoalbuminemia)
- Variable metabolism (inflammation, organ dysfunction)
- Augmented renal clearance or acute kidney injury

**Dosing Challenges:**
- Rapid changes in organ function
- Need for higher doses initially
- Therapeutic drug monitoring essential

Understanding special populations enables safe and effective drug therapy tailored to individual patient needs and vulnerabilities.''',
                    'order': 2,
                    'duration_minutes': 35
                },
                {
                    'title': 'Adverse Drug Reactions and Medication Safety',
                    'content': '''Medication safety is a critical component of healthcare quality. Understanding adverse drug reactions, medication errors, and safety strategies protects patients and improves outcomes.

**ADVERSE DRUG REACTIONS (ADRs):**

**Classification:**
- Type A: Augmented (predictable, dose-dependent)
- Type B: Bizarre (unpredictable, not dose-dependent)
- Type C: Chronic (cumulative dose)
- Type D: Delayed (latency period)
- Type E: End-of-use (withdrawal)

**Common ADRs by System:**

**Cardiovascular:**
- QT prolongation → torsades de pointes
- Hypotension (antihypertensives)
- Bradycardia (beta-blockers, digoxin)
- Hypertension (NSAIDs, decongestants)

**Gastrointestinal:**
- Nausea/vomiting (opioids, chemotherapy)
- Diarrhea (antibiotics, laxatives)
- Constipation (opioids, anticholinergics)
- GI bleeding (NSAIDs, anticoagulants)

**Renal:**
- Acute kidney injury (NSAIDs, aminoglycosides, contrast)
- Electrolyte disturbances (diuretics)
- Interstitial nephritis (PPIs, antibiotics)

**Hepatic:**
- Hepatotoxicity (acetaminophen, isoniazid, statins)
- Cholestasis (anabolic steroids)

**Hematologic:**
- Bleeding (anticoagulants, antiplatelets)
- Thrombocytopenia (heparin, valproic acid)
- Agranulocytosis (clozapine, carbimazole)
- Aplastic anemia (chloramphenicol)

**Dermatologic:**
- Rash (antibiotics, anticonvulsants)
- Stevens-Johnson syndrome (sulfonamides, anticonvulsants)
- Photosensitivity (tetracyclines, fluoroquinolones)

**Neurologic:**
- Seizures (tramadol, bupropion)
- Extrapyramidal symptoms (antipsychotics)
- Peripheral neuropathy (isoniazid, vincristine)

**SERIOUS ADRs:**

**Anaphylaxis:**
- IgE-mediated hypersensitivity
- Symptoms: Urticaria, angioedema, bronchospasm, hypotension
- Common causes: Penicillins, NSAIDs, contrast media
- Treatment: Epinephrine 0.3-0.5 mg IM, antihistamines, corticosteroids

**Serotonin Syndrome:**
- Excess serotonergic activity
- Triad: Mental status changes, autonomic hyperactivity, neuromuscular abnormalities
- Causes: SSRIs + MAOIs, tramadol, linezolid
- Treatment: Discontinue agents, supportive care, cyproheptadine

**Neuroleptic Malignant Syndrome:**
- Idiosyncratic reaction to antipsychotics
- Features: Hyperthermia, rigidity, altered mental status, autonomic instability
- Treatment: Discontinue antipsychotic, supportive care, dantrolene, bromocriptine

**Drug-Induced Liver Injury (DILI):**
- Leading cause of acute liver failure
- Common causes: Acetaminophen, antibiotics, NSAIDs, herbal products
- Patterns: Hepatocellular, cholestatic, mixed
- Management: Discontinue drug, supportive care, N-acetylcysteine (acetaminophen)

**MEDICATION ERRORS:**

**Types:**
- **Prescribing Errors:** Wrong drug, dose, route, frequency
- **Transcription Errors:** Misreading handwriting, decimal points
- **Dispensing Errors:** Wrong drug or strength dispensed
- **Administration Errors:** Wrong patient, time, route
- **Monitoring Errors:** Failure to monitor or act on results

**High-Alert Medications:**
- Insulin
- Anticoagulants (heparin, warfarin)
- Opioids
- Chemotherapy
- Concentrated electrolytes (KCl, NaCl)

**Look-Alike/Sound-Alike (LASA) Drugs:**
- Hydroxyzine/hydralazine
- Celebrex/Cerebyx
- Zantac/Zyrtec
- Strategies: Tall man lettering (hydrOXYzine vs. hydrALAZINE)

**Contributing Factors:**
- Illegible handwriting
- Verbal orders
- Interruptions and distractions
- Fatigue
- Inadequate training
- System failures

**MEDICATION SAFETY STRATEGIES:**

**System-Level:**
- **Computerized Physician Order Entry (CPOE):**
  * Eliminates handwriting errors
  * Built-in checks and alerts
  * Reduces errors by 50-80%

- **Clinical Decision Support Systems (CDSS):**
  * Drug interaction alerts
  * Allergy checking
  * Dose range checking
  * Duplicate therapy alerts

- **Barcode Medication Administration (BCMA):**
  * Verifies right patient, drug, dose, route, time
  * Reduces administration errors

- **Smart Infusion Pumps:**
  * Dose limits
  * Alerts for unsafe rates
  * Reduces IV medication errors

- **Automated Dispensing Cabinets:**
  * Controlled access
  * Inventory management
  * Reduces dispensing errors

**Process-Level:**
- **Standardization:**
  * Standard concentrations
  * Standard order sets
  * Protocols and guidelines

- **Independent Double Checks:**
  * High-alert medications
  * Chemotherapy
  * Pediatric doses

- **Medication Reconciliation:**
  * At transitions of care
  * Admission, transfer, discharge
  * Prevents omissions and duplications

- **Failure Mode and Effects Analysis (FMEA):**
  * Proactive risk assessment
  * Identify potential failures
  * Implement preventive measures

**Individual-Level:**
- **Five Rights:**
  * Right patient
  * Right drug
  * Right dose
  * Right route
  * Right time
  * (Plus: Right documentation, right reason, right to refuse)

- **Read Back:**
  * Verbal orders
  * Critical values
  * Prevents miscommunication

- **Do Not Use Abbreviations:**
  * U (unit) → write "unit"
  * IU (international unit) → write "international unit"
  * QD (daily) → write "daily"
  * MS (morphine sulfate) → write full name

**PATIENT EDUCATION:**

**Essential Information:**
- Drug name (generic and brand)
- Purpose and expected benefits
- Dose and administration instructions
- Duration of therapy
- Common side effects
- Serious side effects to report
- Drug interactions and precautions
- Storage instructions

**Teach-Back Method:**
- Ask patient to explain in their own words
- Verify understanding
- Correct misunderstandings

**Written Materials:**
- Medication guides
- Patient information leaflets
- Pictograms for low literacy

**REPORTING AND LEARNING:**

**Adverse Event Reporting:**
- MedWatch (FDA)
- ISMP (Institute for Safe Medication Practices)
- Institutional reporting systems
- Encourages voluntary reporting

**Root Cause Analysis (RCA):**
- Systematic investigation
- Identify underlying causes
- Develop action plans
- Prevent recurrence

**Just Culture:**
- Distinguish human error from reckless behavior
- Focus on system improvements
- Encourage reporting without fear
- Accountability for reckless actions

**SPECIAL CONSIDERATIONS:**

**Pediatric Safety:**
- Weight-based dosing errors
- Decimal point errors
- Lack of pediatric formulations
- Off-label use

**Geriatric Safety:**
- Polypharmacy
- Cognitive impairment
- Beers Criteria
- Medication reconciliation

**Transitions of Care:**
- Admission
- Transfer between units
- Discharge
- High risk for errors and ADRs

**QUALITY IMPROVEMENT:**

**Metrics:**
- ADR rate
- Medication error rate
- Preventable ADR rate
- Near-miss events
- Time to error detection

**Continuous Improvement:**
- Regular audits
- Feedback to staff
- Education and training
- Technology updates
- Culture of safety

Medication safety requires a multifaceted approach involving systems, processes, and people working together to prevent harm and optimize patient outcomes.''',
                    'order': 3,
                    'duration_minutes': 35
                }
            ]
            
            for lesson_data in lessons_data:
                Lesson.objects.create(module=module6, **lesson_data)
            
            self.stdout.write(self.style.SUCCESS(f'Created {len(lessons_data)} lessons for {module6.title}'))
