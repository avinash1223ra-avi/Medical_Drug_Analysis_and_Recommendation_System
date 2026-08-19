from django.core.management.base import BaseCommand
from drugs.models import Drug, DrugCategory
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = 'Load sample drugs into the database'

    def handle(self, *args, **options):
        # Get or create admin user
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'is_staff': True,
                'is_superuser': True
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()

        # Create drug categories
        categories_data = [
            {'name': 'Antibiotics', 'description': 'Medicines that fight bacterial infections'},
            {'name': 'Pain Relievers', 'description': 'Medicines used to relieve pain'},
            {'name': 'Antihypertensives', 'description': 'Medicines used to treat high blood pressure'},
            {'name': 'Antidiabetics', 'description': 'Medicines used to treat diabetes'},
            {'name': 'Antacids', 'description': 'Medicines used to treat stomach acidity'},
            {'name': 'Vitamins', 'description': 'Essential nutrients for body function'},
            {'name': 'Antihistamines', 'description': 'Medicines used to treat allergies'},
            {'name': 'Antidepressants', 'description': 'Medicines used to treat depression'},
            {'name': 'Cardiovascular', 'description': 'Medicines for heart and blood vessel conditions'},
            {'name': 'Respiratory', 'description': 'Medicines for breathing and lung conditions'},
            {'name': 'Gastrointestinal', 'description': 'Medicines for digestive system disorders'},
            {'name': 'Neurological', 'description': 'Medicines for nervous system conditions'},
            {'name': 'Dermatological', 'description': 'Medicines for skin conditions'},
            {'name': 'Hormonal', 'description': 'Medicines affecting hormone levels'},
            {'name': 'Immunosuppressants', 'description': 'Medicines that suppress immune system'},
            {'name': 'Antifungals', 'description': 'Medicines that fight fungal infections'},
            {'name': 'Antivirals', 'description': 'Medicines that fight viral infections'},
            {'name': 'Muscle Relaxants', 'description': 'Medicines that relax muscles'},
            {'name': 'Sleep Aids', 'description': 'Medicines to help with sleep'},
            {'name': 'Cold & Flu', 'description': 'Medicines for cold and flu symptoms'},
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = DrugCategory.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            categories[cat_data['name']] = category

        # Sample drugs data
        drugs_data = [
            {
                'name': 'Amoxicillin',
                'generic_name': 'Amoxicillin',
                'category': 'Antibiotics',
                'description': 'Broad-spectrum antibiotic used to treat various bacterial infections',
                'dosage_form': 'Capsule',
                'strength': '500mg',
                'manufacturer': 'Generic Pharma',
                'indication': 'Treatment of respiratory tract infections, urinary tract infections, skin infections',
                'contraindications': 'Allergy to penicillin, severe liver disease',
                'side_effects': 'Nausea, vomiting, diarrhea, rash',
                'interactions': 'May interact with warfarin, methotrexate',
                'storage_conditions': 'Store at room temperature, protect from moisture'
            },
            {
                'name': 'Paracetamol',
                'generic_name': 'Acetaminophen',
                'category': 'Pain Relievers',
                'description': 'Common pain reliever and fever reducer',
                'dosage_form': 'Tablet',
                'strength': '500mg',
                'manufacturer': 'MediCorp',
                'indication': 'Pain relief, fever reduction',
                'contraindications': 'Severe liver disease, allergy to acetaminophen',
                'side_effects': 'Rare: skin rash, liver damage with overdose',
                'interactions': 'May interact with warfarin',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Metformin',
                'generic_name': 'Metformin HCl',
                'category': 'Antidiabetics',
                'description': 'First-line medication for type 2 diabetes',
                'dosage_form': 'Tablet',
                'strength': '500mg',
                'manufacturer': 'DiabCare Pharma',
                'indication': 'Type 2 diabetes management',
                'contraindications': 'Severe kidney disease, liver disease',
                'side_effects': 'Nausea, diarrhea, metallic taste',
                'interactions': 'May interact with alcohol, contrast agents',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Lisinopril',
                'generic_name': 'Lisinopril',
                'category': 'Antihypertensives',
                'description': 'ACE inhibitor used to treat high blood pressure',
                'dosage_form': 'Tablet',
                'strength': '10mg',
                'manufacturer': 'CardioMed',
                'indication': 'Hypertension, heart failure',
                'contraindications': 'Pregnancy, bilateral renal artery stenosis',
                'side_effects': 'Dry cough, dizziness, fatigue',
                'interactions': 'May interact with potassium supplements',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Omeprazole',
                'generic_name': 'Omeprazole',
                'category': 'Antacids',
                'description': 'Proton pump inhibitor for acid-related disorders',
                'dosage_form': 'Capsule',
                'strength': '20mg',
                'manufacturer': 'GastroPharm',
                'indication': 'GERD, peptic ulcers, acid reflux',
                'contraindications': 'Hypersensitivity to omeprazole',
                'side_effects': 'Headache, nausea, diarrhea',
                'interactions': 'May affect absorption of other drugs',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Vitamin D3',
                'generic_name': 'Cholecalciferol',
                'category': 'Vitamins',
                'description': 'Essential vitamin for bone health and immune function',
                'dosage_form': 'Softgel',
                'strength': '1000 IU',
                'manufacturer': 'NutriVita',
                'indication': 'Vitamin D deficiency, bone health',
                'contraindications': 'Hypercalcemia, kidney stones',
                'side_effects': 'Rare: nausea, weakness',
                'interactions': 'May interact with calcium supplements',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Cetirizine',
                'generic_name': 'Cetirizine HCl',
                'category': 'Antihistamines',
                'description': 'Second-generation antihistamine for allergy relief',
                'dosage_form': 'Tablet',
                'strength': '10mg',
                'manufacturer': 'AllergyMed',
                'indication': 'Allergic rhinitis, urticaria',
                'contraindications': 'Hypersensitivity to cetirizine',
                'side_effects': 'Drowsiness, dry mouth, fatigue',
                'interactions': 'May enhance effects of alcohol',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Sertraline',
                'generic_name': 'Sertraline HCl',
                'category': 'Antidepressants',
                'description': 'SSRI antidepressant for depression and anxiety',
                'dosage_form': 'Tablet',
                'strength': '50mg',
                'manufacturer': 'PsychoMed',
                'indication': 'Major depression, anxiety disorders',
                'contraindications': 'Concurrent use with MAOIs',
                'side_effects': 'Nausea, insomnia, sexual dysfunction',
                'interactions': 'May interact with warfarin, other antidepressants',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Ibuprofen',
                'generic_name': 'Ibuprofen',
                'category': 'Pain Relievers',
                'description': 'NSAID for pain relief and inflammation reduction',
                'dosage_form': 'Tablet',
                'strength': '400mg',
                'manufacturer': 'PainRelief Corp',
                'indication': 'Pain relief, inflammation, fever',
                'contraindications': 'Active peptic ulcer, severe heart failure',
                'side_effects': 'Stomach upset, dizziness, headache',
                'interactions': 'May interact with blood thinners',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Aspirin',
                'generic_name': 'Acetylsalicylic Acid',
                'category': 'Pain Relievers',
                'description': 'NSAID with antiplatelet properties',
                'dosage_form': 'Tablet',
                'strength': '75mg',
                'manufacturer': 'CardioPharm',
                'indication': 'Pain relief, cardiovascular protection',
                'contraindications': 'Active bleeding, severe asthma',
                'side_effects': 'Stomach irritation, bleeding risk',
                'interactions': 'May interact with blood thinners',
                'storage_conditions': 'Store at room temperature'
            },
            # Additional Antibiotics
            {
                'name': 'Ciprofloxacin',
                'generic_name': 'Ciprofloxacin HCl',
                'category': 'Antibiotics',
                'description': 'Broad-spectrum fluoroquinolone antibiotic',
                'dosage_form': 'Tablet',
                'strength': '500mg',
                'manufacturer': 'AntibioCorp',
                'indication': 'Urinary tract infections, respiratory infections',
                'contraindications': 'Pregnancy, tendon disorders',
                'side_effects': 'Nausea, diarrhea, tendon rupture risk',
                'interactions': 'May interact with antacids, warfarin',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Azithromycin',
                'generic_name': 'Azithromycin',
                'category': 'Antibiotics',
                'description': 'Macrolide antibiotic with long half-life',
                'dosage_form': 'Tablet',
                'strength': '250mg',
                'manufacturer': 'MacroMed',
                'indication': 'Respiratory infections, skin infections',
                'contraindications': 'Severe liver disease',
                'side_effects': 'Nausea, diarrhea, abdominal pain',
                'interactions': 'May interact with warfarin, digoxin',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Cephalexin',
                'generic_name': 'Cephalexin',
                'category': 'Antibiotics',
                'description': 'First-generation cephalosporin antibiotic',
                'dosage_form': 'Capsule',
                'strength': '500mg',
                'manufacturer': 'CephPharm',
                'indication': 'Skin infections, respiratory infections',
                'contraindications': 'Allergy to cephalosporins',
                'side_effects': 'Diarrhea, nausea, rash',
                'interactions': 'May interact with probenecid',
                'storage_conditions': 'Store at room temperature'
            },
            # Additional Pain Relievers
            {
                'name': 'Naproxen',
                'generic_name': 'Naproxen Sodium',
                'category': 'Pain Relievers',
                'description': 'NSAID for pain and inflammation',
                'dosage_form': 'Tablet',
                'strength': '220mg',
                'manufacturer': 'PainFree Corp',
                'indication': 'Arthritis pain, menstrual cramps',
                'contraindications': 'Active peptic ulcer, severe heart failure',
                'side_effects': 'Stomach upset, dizziness, headache',
                'interactions': 'May interact with blood thinners',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Tramadol',
                'generic_name': 'Tramadol HCl',
                'category': 'Pain Relievers',
                'description': 'Opioid analgesic for moderate to severe pain',
                'dosage_form': 'Tablet',
                'strength': '50mg',
                'manufacturer': 'PainRelief Plus',
                'indication': 'Moderate to severe pain',
                'contraindications': 'Severe respiratory depression, MAOI use',
                'side_effects': 'Dizziness, nausea, constipation',
                'interactions': 'May interact with alcohol, other opioids',
                'storage_conditions': 'Store at room temperature'
            },
            # Additional Antihypertensives
            {
                'name': 'Amlodipine',
                'generic_name': 'Amlodipine Besylate',
                'category': 'Antihypertensives',
                'description': 'Calcium channel blocker for hypertension',
                'dosage_form': 'Tablet',
                'strength': '5mg',
                'manufacturer': 'CardioVita',
                'indication': 'Hypertension, angina',
                'contraindications': 'Severe hypotension',
                'side_effects': 'Swelling, dizziness, flushing',
                'interactions': 'May interact with grapefruit juice',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Losartan',
                'generic_name': 'Losartan Potassium',
                'category': 'Antihypertensives',
                'description': 'ARB for hypertension and heart failure',
                'dosage_form': 'Tablet',
                'strength': '50mg',
                'manufacturer': 'HeartGuard',
                'indication': 'Hypertension, diabetic nephropathy',
                'contraindications': 'Pregnancy, bilateral renal artery stenosis',
                'side_effects': 'Dizziness, fatigue, hyperkalemia',
                'interactions': 'May interact with potassium supplements',
                'storage_conditions': 'Store at room temperature'
            },
            # Additional Antidiabetics
            {
                'name': 'Glipizide',
                'generic_name': 'Glipizide',
                'category': 'Antidiabetics',
                'description': 'Sulfonylurea for type 2 diabetes',
                'dosage_form': 'Tablet',
                'strength': '5mg',
                'manufacturer': 'DiabControl',
                'indication': 'Type 2 diabetes management',
                'contraindications': 'Type 1 diabetes, severe liver disease',
                'side_effects': 'Hypoglycemia, weight gain',
                'interactions': 'May interact with alcohol, beta-blockers',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Insulin Glargine',
                'generic_name': 'Insulin Glargine',
                'category': 'Antidiabetics',
                'description': 'Long-acting insulin for diabetes',
                'dosage_form': 'Injection',
                'strength': '100 units/mL',
                'manufacturer': 'InsulinCorp',
                'indication': 'Type 1 and type 2 diabetes',
                'contraindications': 'Hypoglycemia',
                'side_effects': 'Hypoglycemia, injection site reactions',
                'interactions': 'May interact with alcohol, beta-blockers',
                'storage_conditions': 'Refrigerate, do not freeze'
            },
            # Cardiovascular Medicines
            {
                'name': 'Atorvastatin',
                'generic_name': 'Atorvastatin Calcium',
                'category': 'Cardiovascular',
                'description': 'HMG-CoA reductase inhibitor for cholesterol',
                'dosage_form': 'Tablet',
                'strength': '20mg',
                'manufacturer': 'CholestCorp',
                'indication': 'High cholesterol, cardiovascular protection',
                'contraindications': 'Active liver disease, pregnancy',
                'side_effects': 'Muscle pain, liver enzyme elevation',
                'interactions': 'May interact with grapefruit juice, warfarin',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Digoxin',
                'generic_name': 'Digoxin',
                'category': 'Cardiovascular',
                'description': 'Cardiac glycoside for heart failure',
                'dosage_form': 'Tablet',
                'strength': '0.25mg',
                'manufacturer': 'HeartBeat Pharma',
                'indication': 'Heart failure, atrial fibrillation',
                'contraindications': 'Ventricular fibrillation, severe AV block',
                'side_effects': 'Nausea, vomiting, arrhythmias',
                'interactions': 'May interact with diuretics, quinidine',
                'storage_conditions': 'Store at room temperature'
            },
            # Respiratory Medicines
            {
                'name': 'Albuterol',
                'generic_name': 'Albuterol Sulfate',
                'category': 'Respiratory',
                'description': 'Bronchodilator for asthma and COPD',
                'dosage_form': 'Inhaler',
                'strength': '90mcg',
                'manufacturer': 'BreatheEasy',
                'indication': 'Asthma, COPD, bronchospasm',
                'contraindications': 'Hypersensitivity to albuterol',
                'side_effects': 'Tremor, nervousness, tachycardia',
                'interactions': 'May interact with beta-blockers',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Montelukast',
                'generic_name': 'Montelukast Sodium',
                'category': 'Respiratory',
                'description': 'Leukotriene receptor antagonist for asthma',
                'dosage_form': 'Tablet',
                'strength': '10mg',
                'manufacturer': 'AsthmaCare',
                'indication': 'Asthma prevention, allergic rhinitis',
                'contraindications': 'Hypersensitivity to montelukast',
                'side_effects': 'Headache, dizziness, abdominal pain',
                'interactions': 'May interact with phenobarbital',
                'storage_conditions': 'Store at room temperature'
            },
            # Gastrointestinal Medicines
            {
                'name': 'Ranitidine',
                'generic_name': 'Ranitidine HCl',
                'category': 'Gastrointestinal',
                'description': 'H2 receptor antagonist for acid reduction',
                'dosage_form': 'Tablet',
                'strength': '150mg',
                'manufacturer': 'GastroRelief',
                'indication': 'GERD, peptic ulcers, acid reflux',
                'contraindications': 'Hypersensitivity to ranitidine',
                'side_effects': 'Headache, dizziness, constipation',
                'interactions': 'May interact with warfarin, phenytoin',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Loperamide',
                'generic_name': 'Loperamide HCl',
                'category': 'Gastrointestinal',
                'description': 'Antidiarrheal medication',
                'dosage_form': 'Capsule',
                'strength': '2mg',
                'manufacturer': 'DigestCare',
                'indication': 'Acute and chronic diarrhea',
                'contraindications': 'Severe colitis, bacterial diarrhea',
                'side_effects': 'Constipation, abdominal pain, dizziness',
                'interactions': 'May interact with quinidine',
                'storage_conditions': 'Store at room temperature'
            },
            # Neurological Medicines
            {
                'name': 'Gabapentin',
                'generic_name': 'Gabapentin',
                'category': 'Neurological',
                'description': 'Anticonvulsant for seizures and neuropathic pain',
                'dosage_form': 'Capsule',
                'strength': '300mg',
                'manufacturer': 'NeuroPharm',
                'indication': 'Seizures, neuropathic pain, restless legs',
                'contraindications': 'Hypersensitivity to gabapentin',
                'side_effects': 'Dizziness, drowsiness, peripheral edema',
                'interactions': 'May interact with alcohol, antacids',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Diazepam',
                'generic_name': 'Diazepam',
                'category': 'Neurological',
                'description': 'Benzodiazepine for anxiety and muscle spasms',
                'dosage_form': 'Tablet',
                'strength': '5mg',
                'manufacturer': 'AnxietyRelief',
                'indication': 'Anxiety, muscle spasms, seizures',
                'contraindications': 'Severe respiratory insufficiency',
                'side_effects': 'Drowsiness, dizziness, dependence',
                'interactions': 'May interact with alcohol, opioids',
                'storage_conditions': 'Store at room temperature'
            },
            # Dermatological Medicines
            {
                'name': 'Hydrocortisone',
                'generic_name': 'Hydrocortisone',
                'category': 'Dermatological',
                'description': 'Topical corticosteroid for skin inflammation',
                'dosage_form': 'Cream',
                'strength': '1%',
                'manufacturer': 'SkinCare Plus',
                'indication': 'Eczema, dermatitis, skin inflammation',
                'contraindications': 'Viral skin infections, fungal infections',
                'side_effects': 'Skin thinning, burning, itching',
                'interactions': 'May interact with other topical medications',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Clotrimazole',
                'generic_name': 'Clotrimazole',
                'category': 'Antifungals',
                'description': 'Antifungal medication for skin infections',
                'dosage_form': 'Cream',
                'strength': '1%',
                'manufacturer': 'FungalFree',
                'indication': 'Athlete\'s foot, ringworm, yeast infections',
                'contraindications': 'Hypersensitivity to clotrimazole',
                'side_effects': 'Skin irritation, burning, itching',
                'interactions': 'May interact with other topical medications',
                'storage_conditions': 'Store at room temperature'
            },
            # Hormonal Medicines
            {
                'name': 'Levothyroxine',
                'generic_name': 'Levothyroxine Sodium',
                'category': 'Hormonal',
                'description': 'Thyroid hormone replacement',
                'dosage_form': 'Tablet',
                'strength': '50mcg',
                'manufacturer': 'ThyroidCare',
                'indication': 'Hypothyroidism, goiter',
                'contraindications': 'Hyperthyroidism, adrenal insufficiency',
                'side_effects': 'Palpitations, weight loss, insomnia',
                'interactions': 'May interact with antacids, iron supplements',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Metformin Extended Release',
                'generic_name': 'Metformin HCl ER',
                'category': 'Antidiabetics',
                'description': 'Extended-release metformin for diabetes',
                'dosage_form': 'Tablet',
                'strength': '500mg',
                'manufacturer': 'DiabCare ER',
                'indication': 'Type 2 diabetes management',
                'contraindications': 'Severe kidney disease, liver disease',
                'side_effects': 'Nausea, diarrhea, metallic taste',
                'interactions': 'May interact with alcohol, contrast agents',
                'storage_conditions': 'Store at room temperature'
            },
            # Cold & Flu Medicines
            {
                'name': 'Pseudoephedrine',
                'generic_name': 'Pseudoephedrine HCl',
                'category': 'Cold & Flu',
                'description': 'Decongestant for nasal congestion',
                'dosage_form': 'Tablet',
                'strength': '30mg',
                'manufacturer': 'ColdRelief',
                'indication': 'Nasal congestion, sinus pressure',
                'contraindications': 'Severe hypertension, MAOI use',
                'side_effects': 'Insomnia, nervousness, dry mouth',
                'interactions': 'May interact with MAOIs, caffeine',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Dextromethorphan',
                'generic_name': 'Dextromethorphan HBr',
                'category': 'Cold & Flu',
                'description': 'Cough suppressant for dry cough',
                'dosage_form': 'Syrup',
                'strength': '15mg/5mL',
                'manufacturer': 'CoughStop',
                'indication': 'Dry cough suppression',
                'contraindications': 'MAOI use, severe liver disease',
                'side_effects': 'Drowsiness, dizziness, nausea',
                'interactions': 'May interact with MAOIs, alcohol',
                'storage_conditions': 'Store at room temperature'
            },
            # Sleep Aids
            {
                'name': 'Melatonin',
                'generic_name': 'Melatonin',
                'category': 'Sleep Aids',
                'description': 'Natural sleep hormone supplement',
                'dosage_form': 'Tablet',
                'strength': '3mg',
                'manufacturer': 'SleepWell',
                'indication': 'Sleep disorders, jet lag',
                'contraindications': 'Autoimmune diseases',
                'side_effects': 'Drowsiness, headache, dizziness',
                'interactions': 'May interact with blood thinners',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Diphenhydramine',
                'generic_name': 'Diphenhydramine HCl',
                'category': 'Sleep Aids',
                'description': 'Antihistamine with sedative properties',
                'dosage_form': 'Tablet',
                'strength': '25mg',
                'manufacturer': 'SleepEase',
                'indication': 'Insomnia, allergic reactions',
                'contraindications': 'Glaucoma, severe liver disease',
                'side_effects': 'Drowsiness, dry mouth, blurred vision',
                'interactions': 'May interact with alcohol, CNS depressants',
                'storage_conditions': 'Store at room temperature'
            },
            # Muscle Relaxants
            {
                'name': 'Cyclobenzaprine',
                'generic_name': 'Cyclobenzaprine HCl',
                'category': 'Muscle Relaxants',
                'description': 'Muscle relaxant for muscle spasms',
                'dosage_form': 'Tablet',
                'strength': '10mg',
                'manufacturer': 'MuscleRelax',
                'indication': 'Muscle spasms, musculoskeletal pain',
                'contraindications': 'MAOI use, severe heart failure',
                'side_effects': 'Drowsiness, dry mouth, dizziness',
                'interactions': 'May interact with MAOIs, alcohol',
                'storage_conditions': 'Store at room temperature'
            },
            # Additional Vitamins
            {
                'name': 'Vitamin B12',
                'generic_name': 'Cyanocobalamin',
                'category': 'Vitamins',
                'description': 'Essential vitamin for nerve function',
                'dosage_form': 'Tablet',
                'strength': '1000mcg',
                'manufacturer': 'NutriVita',
                'indication': 'Vitamin B12 deficiency, anemia',
                'contraindications': 'Hypersensitivity to cyanocobalamin',
                'side_effects': 'Rare: itching, rash',
                'interactions': 'May interact with metformin',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Vitamin C',
                'generic_name': 'Ascorbic Acid',
                'category': 'Vitamins',
                'description': 'Antioxidant vitamin for immune support',
                'dosage_form': 'Tablet',
                'strength': '500mg',
                'manufacturer': 'ImmuneBoost',
                'indication': 'Vitamin C deficiency, immune support',
                'contraindications': 'Kidney stones, hemochromatosis',
                'side_effects': 'Diarrhea, nausea with high doses',
                'interactions': 'May interact with warfarin',
                'storage_conditions': 'Store at room temperature'
            },
            # Additional Antihistamines
            {
                'name': 'Loratadine',
                'generic_name': 'Loratadine',
                'category': 'Antihistamines',
                'description': 'Non-sedating antihistamine for allergies',
                'dosage_form': 'Tablet',
                'strength': '10mg',
                'manufacturer': 'AllergyFree',
                'indication': 'Allergic rhinitis, urticaria',
                'contraindications': 'Hypersensitivity to loratadine',
                'side_effects': 'Headache, drowsiness, dry mouth',
                'interactions': 'May interact with ketoconazole',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Fexofenadine',
                'generic_name': 'Fexofenadine HCl',
                'category': 'Antihistamines',
                'description': 'Non-sedating antihistamine for allergies',
                'dosage_form': 'Tablet',
                'strength': '120mg',
                'manufacturer': 'AllergyClear',
                'indication': 'Allergic rhinitis, urticaria',
                'contraindications': 'Hypersensitivity to fexofenadine',
                'side_effects': 'Headache, nausea, drowsiness',
                'interactions': 'May interact with antacids',
                'storage_conditions': 'Store at room temperature'
            },
            # Additional Antidepressants
            {
                'name': 'Fluoxetine',
                'generic_name': 'Fluoxetine HCl',
                'category': 'Antidepressants',
                'description': 'SSRI antidepressant for depression',
                'dosage_form': 'Capsule',
                'strength': '20mg',
                'manufacturer': 'MoodLift',
                'indication': 'Major depression, OCD, panic disorder',
                'contraindications': 'Concurrent use with MAOIs',
                'side_effects': 'Nausea, insomnia, sexual dysfunction',
                'interactions': 'May interact with warfarin, other antidepressants',
                'storage_conditions': 'Store at room temperature'
            },
            {
                'name': 'Bupropion',
                'generic_name': 'Bupropion HCl',
                'category': 'Antidepressants',
                'description': 'Atypical antidepressant for depression and smoking cessation',
                'dosage_form': 'Tablet',
                'strength': '150mg',
                'manufacturer': 'QuitSmoke',
                'indication': 'Major depression, smoking cessation',
                'contraindications': 'Seizure disorder, eating disorders',
                'side_effects': 'Insomnia, dry mouth, weight loss',
                'interactions': 'May interact with MAOIs, alcohol',
                'storage_conditions': 'Store at room temperature'
            }
        ]

        # Create drugs
        created_count = 0
        for drug_data in drugs_data:
            drug, created = Drug.objects.get_or_create(
                name=drug_data['name'],
                defaults={
                    'generic_name': drug_data['generic_name'],
                    'category': categories[drug_data['category']],
                    'description': drug_data['description'],
                    'dosage_form': drug_data['dosage_form'],
                    'strength': drug_data['strength'],
                    'manufacturer': drug_data['manufacturer'],
                    'indication': drug_data['indication'],
                    'contraindications': drug_data['contraindications'],
                    'side_effects': drug_data['side_effects'],
                    'interactions': drug_data['interactions'],
                    'storage_conditions': drug_data['storage_conditions'],
                    'created_by': admin_user,
                    'is_active': True
                }
            )
            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully loaded {created_count} drugs and {len(categories)} categories'
            )
        )
