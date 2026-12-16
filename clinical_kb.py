"""Clinical knowledge base for multi-specialty doctor-style symptom triage."""

EMERGENCY_HELPLINES = [
    {"number": "108", "label": "Emergency Ambulance (24x7)", "category": "Medical / Trauma"},
    {"number": "112", "label": "National Emergency Helpline", "category": "All Emergencies"},
    {"number": "102", "label": "Pregnancy & Child Ambulance", "category": "Maternity / OB-GYN"},
    {"number": "104", "label": "24x7 Health Advisory Helpline", "category": "Doctor Guidance"},
    {"number": "14416", "label": "Tele-MANAS Mental Health Crisis", "category": "24x7 Counseling"},
    {"number": "911", "label": "International / US Emergency", "category": "Emergency Dispatch"},
]

SPECIALTIES = {
    "auto": {
        "id": "auto",
        "name": "Auto-Detect (All Doctors)",
        "doctor_title": "General Triage Physician",
        "icon": "🩺",
        "description": "Automatically identifies the right medical specialist from your symptoms.",
        "quick_prompts": [
            {"label": "🚨 Chest Pain", "text": "I have severe chest pain radiating to my left arm and sweating", "urgent": True},
            {"label": "🚨 Kidney Pain + Fever", "text": "I have severe lower back kidney pain, fever, and blood in urine", "urgent": True},
            {"label": "🚨 Pregnancy Bleeding", "text": "I am pregnant and having heavy vaginal bleeding and cramps", "urgent": True},
            {"label": "🦷 Tooth Abscess", "text": "I have severe toothache with swollen gums and cheek", "urgent": False},
            {"label": "🧴 Skin Rash", "text": "I have an itchy red skin rash spreading on my arms", "urgent": False},
            {"label": "🤒 Fever & Cough", "text": "I have mild fever, cough, and runny nose", "urgent": False},
        ],
    },
    "cardiology": {
        "id": "cardiology",
        "name": "Cardiology (Heart)",
        "doctor_title": "Cardiologist",
        "icon": "❤️",
        "description": "Heart pain, chest tightness, palpitations, blood pressure, and circulation issues.",
        "quick_prompts": [
            {"label": "🚨 Severe Chest Pain", "text": "I have crushing chest pain and shortness of breath", "urgent": True},
            {"label": "💓 Heart Palpitations", "text": "My heart is racing with palpitations and dizziness", "urgent": False},
            {"label": "🩸 High BP Symptoms", "text": "My blood pressure is very high with headache and blurred vision", "urgent": True},
            {"label": "🦵 Swollen Legs", "text": "Both my ankles are swollen and I feel breathless lying down", "urgent": False},
        ],
    },
    "nephrology": {
        "id": "nephrology",
        "name": "Nephrology & Urology (Kidney)",
        "doctor_title": "Nephrologist / Urologist",
        "icon": "🫘",
        "description": "Kidney pain, stones, burning urination, blood in urine, and urine output changes.",
        "quick_prompts": [
            {"label": "🚨 No Urine / Severe Kidney Pain", "text": "I have severe flank kidney pain and cannot pass urine", "urgent": True},
            {"label": "🪨 Kidney Stone Pain", "text": "I have sharp side back pain radiating to groin with nausea", "urgent": False},
            {"label": "🔥 Burning Urination", "text": "I have burning pain while urinating and frequent urge", "urgent": False},
            {"label": "🫧 Foamy Urine & Swelling", "text": "My urine looks foamy and my face and feet are swollen", "urgent": False},
        ],
    },
    "gynecology": {
        "id": "gynecology",
        "name": "Gynecology & Obstetrics",
        "doctor_title": "Gynecologist / Obstetrician",
        "icon": "🌸",
        "description": "Period problems, pelvic pain, PCOS, vaginal infections, and pregnancy care.",
        "quick_prompts": [
            {"label": "🚨 Bleeding in Pregnancy", "text": "I am pregnant and having vaginal bleeding with abdominal pain", "urgent": True},
            {"label": "🚨 Pregnancy High BP", "text": "I am pregnant with severe headache, blurred vision, and face swelling", "urgent": True},
            {"label": "🩸 Heavy Period Cramps", "text": "I have heavy menstrual bleeding and severe period pain", "urgent": False},
            {"label": "⚠️ Missed Period / PCOS", "text": "I have irregular missed periods and pelvic discomfort", "urgent": False},
        ],
    },
    "dermatology": {
        "id": "dermatology",
        "name": "Dermatology (Skin & Hair)",
        "doctor_title": "Dermatologist",
        "icon": "🧴",
        "description": "Rashes, hives, fungal infections, eczema, burns, boils, acne, and hair loss.",
        "quick_prompts": [
            {"label": "🚨 Swollen Lips / Hives", "text": "I have sudden hives with swollen lips and trouble breathing", "urgent": True},
            {"label": "🔥 Skin Burn", "text": "I got a painful skin burn with blisters on my hand", "urgent": False},
            {"label": "🔴 Ringworm / Fungal Rash", "text": "I have circular itchy red patches on my skin", "urgent": False},
            {"label": "😣 Eczema / Dry Itching", "text": "My skin is very dry, red, cracked, and itching badly", "urgent": False},
        ],
    },
    "dentistry": {
        "id": "dentistry",
        "name": "Dentistry (Dental & Oral)",
        "doctor_title": "Dentist / Oral Surgeon",
        "icon": "🦷",
        "description": "Toothache, wisdom tooth pain, gum swelling, abscess, bleeding gums, and jaw pain.",
        "quick_prompts": [
            {"label": "🚨 Jaw Swelling + Fever", "text": "My face and jaw are very swollen from tooth infection with fever and trouble swallowing", "urgent": True},
            {"label": "🦷 Severe Toothache", "text": "I have throbbing tooth pain and swollen gums", "urgent": False},
            {"label": "🩸 Bleeding Gums", "text": "My gums bleed when brushing and I have mouth ulcers", "urgent": False},
            {"label": "😬 Wisdom Tooth Pain", "text": "My back wisdom tooth is hurting and my jaw feels stiff", "urgent": False},
        ],
    },
    "pulmonology": {
        "id": "pulmonology",
        "name": "Pulmonology (Lungs)",
        "doctor_title": "Pulmonologist",
        "icon": "🫁",
        "description": "Breathing trouble, asthma, wheezing, chronic cough, cold, and chest congestion.",
        "quick_prompts": [
            {"label": "🚨 Difficulty Breathing", "text": "I am struggling to breathe and my lips feel bluish", "urgent": True},
            {"label": "💨 Asthma / Wheezing", "text": "I have asthma wheezing and tight chest", "urgent": False},
            {"label": "😷 Persistent Cough", "text": "I have a persistent cough with phlegm and fever", "urgent": False},
            {"label": "✅ Mild Cold", "text": "I have mild cough, sneezing, and runny nose", "urgent": False},
        ],
    },
    "neurology": {
        "id": "neurology",
        "name": "Neurology (Brain & Nerves)",
        "doctor_title": "Neurologist",
        "icon": "🧠",
        "description": "Stroke warning signs, seizures, severe headaches, migraines, vertigo, and numbness.",
        "quick_prompts": [
            {"label": "🚨 Stroke Symptoms", "text": "Sudden face drooping, slurred speech, and arm weakness", "urgent": True},
            {"label": "⚡ Seizure / Fits", "text": "Someone just had a seizure and is confused", "urgent": True},
            {"label": "🤕 Migraine", "text": "I have throbbing one-sided migraine headache with nausea and light sensitivity", "urgent": False},
            {"label": "💫 Vertigo / Numbness", "text": "My head is spinning with tingling numbness in my fingers", "urgent": False},
        ],
    },
    "gastroenterology": {
        "id": "gastroenterology",
        "name": "Gastroenterology (Stomach & Liver)",
        "doctor_title": "Gastroenterologist",
        "icon": "🩺",
        "description": "Abdominal pain, appendicitis signs, vomiting, acidity, diarrhea, and jaundice.",
        "quick_prompts": [
            {"label": "🚨 Blood in Vomit / Stool", "text": "I am vomiting blood and have black tarry stools", "urgent": True},
            {"label": "⚠️ Right Lower Belly Pain", "text": "I have sharp lower right stomach pain with fever and nausea", "urgent": False},
            {"label": "🟡 Yellow Eyes / Jaundice", "text": "My eyes look yellow with dark urine and stomach upset", "urgent": False},
            {"label": "🔥 Acidity / Heartburn", "text": "I have sour burps, acidity, and upper stomach burning", "urgent": False},
        ],
    },
    "orthopedics": {
        "id": "orthopedics",
        "name": "Orthopedics & Trauma",
        "doctor_title": "Orthopedic Specialist",
        "icon": "🦴",
        "description": "Fractures, joint swelling, severe back pain, sprains, cuts, and sports injuries.",
        "quick_prompts": [
            {"label": "🚨 Suspected Fracture", "text": "I fell and think I have a broken bone with heavy bleeding", "urgent": True},
            {"label": "⚠️ Back Pain + Leg Numbness", "text": "I have severe lower back pain shooting down my leg with numbness", "urgent": False},
            {"label": "🦵 Swollen Joint / Sprain", "text": "I twisted my ankle and it is swollen and painful to walk", "urgent": False},
            {"label": "✅ Muscle Soreness", "text": "I have mild neck and shoulder muscle pain", "urgent": False},
        ],
    },
    "ent_eye": {
        "id": "ent_eye",
        "name": "ENT & Ophthalmology (Eye/Ear)",
        "doctor_title": "ENT / Eye Specialist",
        "icon": "👁️",
        "description": "Vision changes, red eye, ear pain, sinusitis, sore throat, and nosebleeds.",
        "quick_prompts": [
            {"label": "🚨 Sudden Vision Loss", "text": "I have sudden blurred vision and severe eye pain", "urgent": True},
            {"label": "👂 Ear Pain / Discharge", "text": "I have sharp earache with fluid discharge and fever", "urgent": False},
            {"label": "👃 Sinus & Sore Throat", "text": "I have sinus headache, blocked nose, and painful sore throat", "urgent": False},
            {"label": "👁️ Red Itchy Eye", "text": "My eye is red, watery, and sticky in the morning", "urgent": False},
        ],
    },
    "endocrinology": {
        "id": "endocrinology",
        "name": "Endocrinology & General Medicine",
        "doctor_title": "Endocrinologist / Physician",
        "icon": "💊",
        "description": "Diabetes highs/lows, thyroid symptoms, viral/dengue fever, fatigue, and anemia.",
        "quick_prompts": [
            {"label": "🚨 Severe Low Blood Sugar", "text": "I am diabetic, sweating, shaking, and confused with very low blood sugar", "urgent": True},
            {"label": "🦟 High Fever + Body Ache", "text": "I have high fever 103, severe joint pain, and skin spots", "urgent": False},
            {"label": "🦋 Thyroid / Fatigue", "text": "I have constant fatigue, weight gain, and hair fall", "urgent": False},
            {"label": "✅ Mild Weakness", "text": "I feel tired and mild body ache since yesterday", "urgent": False},
        ],
    },
}

# Maps everyday casual phrases & Indian-English expressions to clean clinical terms
EVERYDAY_SYNONYMS = {
    # Fever / Heat / Infection
    r"\b(in|body|feeling|too much)\s+heat\b": "fever",
    r"\bbody\s+(is\s+)?hot\b": "fever",
    r"\bfeeling\s+hot\b": "fever",
    r"\btemperature\b": "fever",
    r"\btemp\b": "fever",
    r"\bwarm body\b": "fever",
    r"\bshivering\b": "chills fever",
    r"\bhigh\s+temp(erature)?\b": "high fever",
    # Cardiac / Chest
    r"\bheart\s+(is\s+)?(pain|paining|hurting|aching)\b": "chest pain",
    r"\bheart\s+(problem|issue|checkup)\b": "heart concern",
    r"\bchest\s+(is\s+)?(paining|hurting|aching|heavy|burning|squeezing|tight)\b": "chest pain",
    r"\bpain\s+in\s+(my\s+)?(chest|heart)\b": "chest pain",
    r"\bheart\s+beat(ing)?\s+(very\s+)?fast\b": "heart racing",
    r"\bheart\s+flutter(ing)?\b": "palpitations",
    r"\bhigh\s+bp\b": "high blood pressure",
    r"\bbp\s+(is\s+)?(very\s+)?high\b": "high blood pressure",
    r"\blow\s+bp\b": "low blood pressure",
    # Kidney / Urinary
    r"\bkidney\s+(is\s+)?(pain|paining|hurting|aching|problem|issue)\b": "kidney pain",
    r"\bpain\s+in\s+(my\s+)?kidney\b": "kidney pain",
    r"\bpassing\s+blood\s+in\s+urine\b": "blood in urine",
    r"\bred\s+(colored\s+)?urine\b": "blood in urine",
    r"\bburning\s+(while|when)\s+(peeing|urinating|passing\s+urine)\b": "burning urination",
    r"\bpain\s+(while|when)\s+(peeing|urinating|passing\s+urine)\b": "burning urination",
    r"\b(can'?t|cannot|unable\s+to|stopped)\s+(pee|peeing|pass\s+urine|urinate)\b": "unable to pass urine",
    r"\bno\s+urine\b": "unable to pass urine",
    r"\bfrothy\s+urine\b": "foamy urine",
    # Gynecology / OB-GYN
    r"\b(period|menstrual)\s+(pain|cramp|cramps)\b": "period cramps",
    r"\b(heavy|excessive)\s+(period|periods|menstrual\s+bleeding|bleeding\s+down\s+there)\b": "heavy vaginal bleeding",
    r"\bperiods?\s+(not\s+coming|stopped|late|delayed|irregular|missed)\b": "missed period",
    r"\bwhite\s+discharge\b": "vaginal discharge",
    r"\bexpecting\s+(a\s+)?baby\b": "pregnant",
    r"\bcarrying\s+(a\s+)?baby\b": "pregnant",
    # Dental / Oral
    r"\btooth\s+(is\s+)?(pain|paining|hurting|aching)\b": "toothache",
    r"\bteeth\s+(are\s+)?(pain|paining|hurting|aching)\b": "toothache",
    r"\bpain\s+in\s+(my\s+)?(tooth|teeth|molar)\b": "toothache",
    r"\bcavity\s+pain\b": "toothache",
    r"\bswollen\s+gum\b": "swollen gums",
    r"\bcheek\s+(is\s+)?swollen\b": "facial swelling",
    r"\bmouth\s+sore\b": "mouth ulcer",
    r"\bcanker\s+sore\b": "mouth ulcer",
    # Respiratory / Breathing
    r"\b(out of|catch my|short of)\s+breath\b": "difficulty breathing",
    r"\bgasping\b": "difficulty breathing",
    r"\bbreathing\s+(problem|issue|trouble|hard|fast|heavy)\b": "difficulty breathing",
    r"\b(hard|trouble|unable|struggling)\s+to\s+breathe\b": "difficulty breathing",
    r"\bphlegm\b": "mucus cough",
    r"\bcoughing\s+up\s+blood\b": "blood in cough",
    # Neurological / Stroke
    r"\b(can'?t|cannot|unable to|trouble)\s+(speak|talk)\b": "slurred speech",
    r"\bsudden(ly)?\s+(can'?t|cannot|unable to)\s+(move|lift)\s+(my\s+)?(face|arm|leg|one side)\b": "paralysis",
    r"\b(can'?t|cannot|unable to)\s+move\s+(my\s+)?(face|arm|one side)\b": "paralysis",
    r"\b(face|mouth)\s+(is\s+)?(drooping|twisted|numb)\b": "face drooping",
    r"\b(hand|arm|leg)\s+(is\s+)?(numb|tingling)\b": "tingling numbness",
    r"\bpassed out\b": "unconscious",
    r"\bblacked out\b": "fainting",
    r"\bpins\s+and\s+needles\b": "tingling numbness",
    # Trauma / Bleeding
    r"\bblood.*from\s+gums?\b": "bleeding gums",
    r"\b(heavy|lot of|uncontrolled)\s+blood\s+(is\s+)?(coming|flowing|oozing|pouring)\b": "heavy bleeding",
    r"\bblood\s+(is\s+)?pouring\b": "heavy bleeding",
    r"\b(small|minor|paper)\s+cut\b": "scratch",
    r"\bdeep\s+cut\b": "deep wound",
    r"\bbroke\s+(my\s+)?(arm|leg|bone|hand|wrist|ankle)\b": "broken bone",
    # Stomach / Vomiting / Digestion
    r"\bthrowing up\b": "vomiting",
    r"\bpuking\b": "vomiting",
    r"\b(tummy|belly|abdomen)\s+(is\s+)?(pain|paining|hurting|aching|upset)\b": "stomach pain",
    r"\bpain\s+in\s+(my\s+)?(stomach|tummy|belly|abdomen)\b": "stomach pain",
    r"\bgastric\b": "acidity",
    r"\blooseness\b": "diarrhea",
    r"\bloose\s+motions?\b": "diarrhea",
    r"\byellow\s+(eyes|skin)\b": "jaundice",
    # Eye / ENT / Ortho
    r"\beye\s+(is\s+)?(paining|hurting|aching)\b": "eye pain",
    r"\bear\s+(is\s+)?(paining|hurting|aching)\b": "earache",
    r"\b(can'?t|cannot)\s+see\b": "vision loss",
    r"\b(low|dropped)\s+sugar\b": "low blood sugar",
    r"\bhigh\s+sugar\b": "high blood sugar",
    # Dizziness / Head / General
    r"\bhead\s+(is\s+)?spinning\b": "vertigo",
    r"\bgiddy\b": "dizziness",
    r"\bgiddiness\b": "dizziness",
    r"\bhead\s+(is\s+)?(paining|hurting|aching|throbbing)\b": "headache",
    r"\bpain\s+in\s+(my\s+)?head\b": "headache",
    r"\bthroat\s+(is\s+)?(paining|hurting|scratchy|bad)\b": "sore throat",
    r"\b(not feeling well|feeling unwell|feeling sick|feeling ill|unwell|sick)\b": "general unwellness",
    r"\b(low energy|no energy|exhausted|feeling weak)\b": "fatigue",
    r"\bskin\s+(redness|spots|bumps|allergy)\b": "rash",
}

CLINICAL_CONDITIONS = [
    # ==================== EMERGENCY / VERY URGENT ====================
    {
        "id": "cardiac_emergency",
        "name": "Cardiac / Chest Pain",
        "severity": "EMERGENCY",
        "specialty": "cardiology",
        "patterns": [
            r"\bchest pain\b", r"\bchest tightness\b", r"\bheart attack\b",
            r"\bcrushing pain\b", r"\bpain radiating to (left )?(arm|jaw|back|shoulder)\b",
            r"\bchest pressure\b", r"\bangina\b",
            r"\b(palpitations|heart racing).*(chest|faint|dizzy|breath|sweat)\b",
            r"\bhigh blood pressure.*(chest|blurred vision|confusion|severe headache|breath)\b",
        ],
        "assessment": "Symptoms suggest a potentially life-threatening acute cardiac event (such as myocardial ischemia/heart attack, unstable angina, or hypertensive crisis).",
        "precautions": [
            "STOP all physical exertion immediately and sit upright or rest in a comfortable semi-reclined position.",
            "Do NOT drive yourself to the hospital—call emergency services (108 / 112 / 911) or have someone take you.",
            "Loosen tight clothing around your neck and chest.",
            "If prescribed nitroglycerin for a known heart condition, take only as previously directed by your cardiologist; do NOT take someone else's medication.",
        ],
        "solutions": [
            "Call emergency medical services immediately for ambulance transport and pre-hospital ECG.",
            "Emergency evaluation typically includes a 12-lead ECG, cardiac Troponin blood tests, blood pressure stabilization, and chest imaging.",
            "If conscious and not allergic (and no active bleeding/ulcer), emergency responders often advise chewing 300–325 mg aspirin—confirm with emergency dispatch.",
        ],
        "red_flags": [
            "Pain spreading to arm, jaw, neck, or back",
            "Cold sweats, fainting, sudden nausea, or shortness of breath",
        ],
        "follow_up": "Are you currently sweating, feeling dizzy, or experiencing pain spreading to your arm, jaw, or back?",
    },
    {
        "id": "stroke_neuro_emergency",
        "name": "Stroke / Neurological Emergency",
        "severity": "EMERGENCY",
        "specialty": "neurology",
        "patterns": [
            r"\bstroke\b", r"\bface drooping\b", r"\bslurred speech\b",
            r"\bnumbness on one side\b", r"\bsudden confusion\b", r"\bparalysis\b",
            r"\bseizure\b", r"\bfits\b", r"\bworst headache of my life\b", r"\bthunderclap headache\b",
        ],
        "assessment": "Symptoms indicate a possible acute neurological emergency (stroke, TIA, or active seizure) where every minute is critical for brain preservation.",
        "precautions": [
            "Note the exact time symptoms started—doctors need this to decide urgent clot-busting eligibility.",
            "Do NOT eat, drink water, or take oral pills (risk of choking due to impaired swallowing).",
            "If a seizure is occurring, place the person on their side on a safe surface, cushion their head, and do NOT put anything in their mouth.",
        ],
        "solutions": [
            "Call emergency ambulance (108 / 112 / 911) immediately to reach a stroke-ready hospital.",
            "Immediate hospital workup includes an urgent CT/MRI brain scan and blood glucose check.",
        ],
        "red_flags": [
            "Sudden facial droop, one-sided arm/leg weakness, or garbled speech (FAST signs)",
            "Seizure lasting >5 minutes or repeated seizures without waking up",
        ],
        "follow_up": "At what exact time did the speech, face, or weakness symptoms first begin?",
    },
    {
        "id": "respiratory_emergency",
        "name": "Respiratory Distress",
        "severity": "EMERGENCY",
        "specialty": "pulmonology",
        "patterns": [
            r"\bdifficulty breathing\b", r"\bshortness of breath\b", r"\bcan'?t breathe\b",
            r"\bcannot breathe\b", r"\bwheezing severely\b", r"\bchoking\b",
            r"\bblue lips\b", r"\bbreathless\b", r"\bsuffocating\b", r"\bblood in cough\b",
        ],
        "assessment": "Acute airway or breathing compromise detected. Low blood oxygen can escalate rapidly and requires immediate medical support.",
        "precautions": [
            "Sit upright leaning slightly forward (tripod position); do NOT lie flat.",
            "Move to fresh, cool air and loosen tight collars or belts.",
            "If you have a prescribed rescue inhaler (e.g., salbutamol/albuterol), use it as instructed while seeking emergency care.",
        ],
        "solutions": [
            "Seek emergency ER care or call 108 / 112 immediately for oxygen support and pulse oximetry.",
            "Clinical evaluation includes SpO2 monitoring, nebulization, chest X-ray, and arterial blood gas/lung exam.",
        ],
        "red_flags": [
            "Bluish lips or fingernails, inability to speak full sentences, or chest retractions",
        ],
        "follow_up": "Are you able to speak in full sentences, and do you have a history of asthma or inhaler use?",
    },
    {
        "id": "renal_uro_emergency",
        "name": "Acute Kidney / Urinary Emergency",
        "severity": "EMERGENCY",
        "specialty": "nephrology",
        "patterns": [
            r"\bunable to pass urine\b", r"\bkidney failure\b",
            r"\b(kidney pain|flank pain).{0,35}(fever|chills|blood in urine|unable to pass urine)\b",
            r"\bblood in urine.{0,35}(fever|clots|severe pain|dizziness)\b",
            r"\bsevere\s+kidney\b",
        ],
        "assessment": "Symptoms suggest acute urinary obstruction, pyelonephritis (infected kidney), or acute kidney injury requiring urgent hospital decompression and IV care.",
        "precautions": [
            "Do NOT take over-the-counter NSAID painkillers (like ibuprofen, diclofenac, or naproxen), as they can worsen acute kidney injury.",
            "If you cannot pass urine at all, do NOT force large amounts of water—seek emergency catheterization.",
            "Avoid self-starting leftover antibiotics before a urine culture is taken if you can reach care immediately.",
        ],
        "solutions": [
            "Go to the Emergency Department immediately for bladder/renal ultrasound, blood creatinine/electrolytes, and IV fluids or antibiotics.",
            "Urology or Nephrology consultation will determine if a blocked stone or urinary retention needs urgent relief.",
        ],
        "red_flags": [
            "Complete inability to urinate with lower belly fullness",
            "High fever with shivering and back/flank pain (urosepsis risk)",
        ],
        "follow_up": "When did you last pass urine, and do you have high fever or shivering?",
    },
    {
        "id": "obgyn_emergency",
        "name": "Obstetric / Gynecological Emergency",
        "severity": "EMERGENCY",
        "specialty": "gynecology",
        "patterns": [
            r"\bpregnant.{0,50}(bleeding|blood|hemorrhage|blurred vision|face swelling|seizure|water broke|no movement|reduced movement)\b",
            r"\bpregnant.{0,40}severe\s+(?:abdominal|stomach|pelvic|headache|pain|cramp)\b",
            r"\b(bleeding|heavy bleeding).{0,35}(pregnant|pregnancy|miscarriage|ectopic)\b",
            r"\bectopic\b", r"\bpreeclampsia\b",
            r"\bheavy vaginal bleeding.{0,35}(dizzy|dizziness|faint|clots|soaking|weak)\b",
            r"\bpostpartum.{0,35}(heavy bleeding|fever|foul)\b",
        ],
        "assessment": "High-risk Obstetric/Gynecological emergency (such as pregnancy hemorrhage, ectopic pregnancy, preeclampsia, or severe postpartum/menorrhagia blood loss).",
        "precautions": [
            "Rest lying on your left side (if pregnant) and avoid walking long distances.",
            "Use clean sanitary pads only—do NOT use tampons, insert anything vaginally, or take aspirin/ibuprofen.",
            "Keep track of how many pads are soaked per hour and do not eat/drink in case an emergency procedure is needed.",
        ],
        "solutions": [
            "Go immediately to a Maternity / Emergency Hospital with OB-GYN coverage.",
            "Doctors will perform urgent blood pressure checks, hemoglobin/blood typing, fetal monitoring, and pelvic/obstetric ultrasound.",
        ],
        "red_flags": [
            "Soaking 1+ pad per hour, passing large clots, dizziness, or severe one-sided pelvic pain",
            "In pregnancy: severe headache, vision spots, upper belly pain, or reduced baby movements",
        ],
        "follow_up": "How many weeks pregnant are you (if applicable), and are you feeling lightheaded or soaking pads rapidly?",
    },
    {
        "id": "dental_airway_emergency",
        "name": "Severe Dental Infection / Facial Swelling Emergency",
        "severity": "EMERGENCY",
        "specialty": "dentistry",
        "patterns": [
            r"\b(tooth|toothache|gum|jaw|dental).{0,45}(trouble swallowing|difficulty breathing|can'?t swallow|eye swelling|high fever|spreading swelling)\b",
            r"\bfacial swelling.{0,35}(fever|swallow|breathe|eye)\b",
            r"\bludwig\b",
        ],
        "assessment": "Spreading odontogenic/dental infection (deep space abscess) involving the jaw/neck/eye area carries risk of airway compromise or sepsis.",
        "precautions": [
            "Do NOT apply a hot compress to the outside of a swollen face—heat can spread the infection faster.",
            "Do NOT attempt to pop, squeeze, or drain the gum/cheek swelling yourself.",
            "Stay upright and avoid lying flat if swallowing or breathing feels tight.",
        ],
        "solutions": [
            "Go to an Emergency Hospital with Oral & Maxillofacial Surgery immediately for IV antibiotics and safe surgical drainage.",
            "Do not wait for a routine dental appointment when fever, eye swelling, or swallowing trouble is present.",
        ],
        "red_flags": [
            "Swelling spreading under the chin/neck or toward the eye, difficulty swallowing saliva, or trismus (inability to open mouth)",
        ],
        "follow_up": "Are you having any trouble swallowing saliva, opening your mouth fully, or noticing swelling near your eye or neck?",
    },
    {
        "id": "gi_bleed_emergency",
        "name": "Gastrointestinal Bleeding / Severe Acute Abdomen",
        "severity": "EMERGENCY",
        "specialty": "gastroenterology",
        "patterns": [
            r"\bvomiting blood\b", r"\bblood in (vomit|stool|poop)\b", r"\bblack (tarry )?stool\b",
            r"\bsevere\s+(?:abdominal|stomach) pain.{0,35}(rigid|hard|faint|fever|vomiting blood)\b",
        ],
        "assessment": "Signs point to possible upper/lower GI bleeding or an acute surgical abdomen requiring immediate hospital resuscitation.",
        "precautions": [
            "Do NOT eat food, drink alcohol, or take aspirin/ibuprofen/NSAID painkillers.",
            "Lie down with legs slightly elevated if feeling dizzy or faint.",
        ],
        "solutions": [
            "Seek immediate Emergency Room evaluation for IV fluids, blood count/cross-matching, and urgent gastroenterology/surgical assessment.",
        ],
        "red_flags": [
            "Coffee-ground vomit, bright red blood, black tarry stools, or feeling faint on standing",
        ],
        "follow_up": "Are you taking any blood thinners or frequent painkillers like ibuprofen/aspirin?",
    },
    {
        "id": "trauma_bleeding_emergency",
        "name": "Severe Trauma / Bleeding",
        "severity": "EMERGENCY",
        "specialty": "orthopedics",
        "patterns": [
            r"\bsevere injury\b", r"\bheavy bleeding\b", r"\buncontrolled bleeding\b",
            r"\bhead trauma\b", r"\bunconscious\b", r"\bdeep wound\b", r"\bbroken bone\b",
            r"\bfracture\b", r"\bsevere burn\b", r"\baccident\b",
        ],
        "assessment": "Major trauma, active hemorrhage, suspected fracture, or deep burn detected—requires emergency stabilization.",
        "precautions": [
            "For active bleeding: apply firm, direct, continuous pressure with a clean cloth/gauze; do NOT remove soaked layers—add more on top.",
            "For suspected fracture or head/neck injury: immobilize the area and do NOT try to straighten a deformed limb or move the person unnecessarily.",
            "For burns: cool gently with clean cool (not ice-cold) running water; do NOT apply butter, toothpaste, oil, or cotton directly to raw skin.",
        ],
        "solutions": [
            "Call emergency services (108 / 112 / 911) or go to a Trauma ER immediately for wound closure, tetanus prophylaxis, X-ray, and stabilization.",
        ],
        "red_flags": [
            "Spurting blood, numbness/coldness below an injury, loss of consciousness, or vomiting after head injury",
        ],
        "follow_up": "Is the bleeding slowing with direct pressure, and is the injured person fully awake and alert?",
    },
    {
        "id": "allergy_poison_crisis_emergency",
        "name": "Severe Allergic Reaction / Poisoning / Crisis",
        "severity": "EMERGENCY",
        "specialty": "dermatology",
        "patterns": [
            r"\banaphylaxis\b", r"\bswollen throat\b", r"\bswelling of lips\b",
            r"\bsevere allergy\b", r"\bpoisoning\b", r"\boverdose\b",
            r"\b(throat|tongue|lips).{0,25}(swelling|swollen|closing)\b",
            r"\bface\s+(swelling|swollen).{0,30}(breath|swallow|hives|allergy)\b",
            r"\bhives.{0,35}(breath|swallow|swell|dizzy)\b",
            r"\b(kill myself|suicid|self harm|end my life)\b",
        ],
        "assessment": "Potential anaphylaxis (airway-threatening allergic reaction), toxic ingestion/overdose, or acute mental health crisis.",
        "precautions": [
            "If an EpiPen (epinephrine auto-injector) is available for severe allergy, administer immediately into the outer mid-thigh.",
            "For suspected poisoning/overdose: do NOT induce vomiting unless explicitly told by Poison Control; keep the container/pill bottle for doctors.",
            "If in emotional crisis: do not stay alone—reach out to a trusted person nearby right now.",
        ],
        "solutions": [
            "Call Emergency Services (108 / 112 / 911) immediately. For mental health crisis in India call Tele-MANAS (14416) or Kiran (1800-599-0019); in US call/text 988.",
            "Emergency care provides epinephrine, airway protection, antidotes, or crisis stabilization.",
        ],
        "red_flags": [
            "Hoarse voice, throat tightness, widespread hives with dizziness, or drowsiness after ingestion",
        ],
        "follow_up": "What triggered the reaction or was ingested, and is there any throat tightness right now?",
    },
    {
        "id": "diabetic_eye_emergency",
        "name": "Diabetic / Sudden Vision Emergency",
        "severity": "EMERGENCY",
        "specialty": "ent_eye",
        "patterns": [
            r"\bvision loss\b", r"\bsudden blurred vision.*(eye pain|headache|pregnant)\b",
            r"\bchemical.*eye\b", r"\bsevere eye pain\b",
            r"\blow blood sugar.*(confus|faint|shaki|sweat|unconscious)\b",
            r"\b(blood sugar|glucose).*(350|400|500|below 50|under 55|fruity breath)\b",
        ],
        "assessment": "Acute ocular emergency (glaucoma/retinal/chemical injury) or dangerous hypo/hyperglycemic metabolic crisis.",
        "precautions": [
            "For chemical eye splash: flush the eye continuously with clean lukewarm water for at least 15–20 minutes while removing contact lenses; do NOT rub the eye.",
            "For suspected low blood sugar (if awake and able to swallow): give 15g fast-acting sugar (3–4 glucose tablets, 1/2 cup fruit juice, or 1 tbsp sugar/honey) and recheck in 15 minutes. If unconscious, give NOTHING by mouth.",
        ],
        "solutions": [
            "Seek immediate Emergency Department / Ophthalmologist / Endocrinologist care.",
        ],
        "red_flags": [
            "Curtain over vision, halos around lights with nausea, or drowsiness/fruity breath",
        ],
        "follow_up": "If diabetic, what is your current blood sugar reading if you have a glucometer nearby?",
    },

    # ==================== URGENT (SAME-DAY DOCTOR CARE) ====================
    {
        "id": "cardiology_urgent",
        "name": "Palpitations / Blood Pressure / Edema Concern",
        "severity": "URGENT",
        "specialty": "cardiology",
        "patterns": [
            r"\bpalpitations\b", r"\bheart racing\b", r"\birregular heartbeat\b",
            r"\bhigh blood pressure\b", r"\blow blood pressure\b", r"\bheart concern\b",
            r"\bswollen (ankles|legs|feet)\b", r"\borthopnea\b",
        ],
        "assessment": "Cardiovascular symptoms (arrhythmia, blood pressure elevation, or fluid retention) requiring same-day clinical evaluation to rule out underlying heart strain.",
        "precautions": [
            "Sit calmly, avoid caffeine, energy drinks, nicotine, and strenuous exercise today.",
            "Do NOT abruptly stop prescribed blood pressure or heart medications without speaking to your doctor.",
            "Elevate swollen legs while resting and reduce salty foods today.",
        ],
        "solutions": [
            "Consult a Cardiologist or Urgent Care physician today for resting blood pressure checks, ECG, echocardiogram, and blood tests (electrolytes, thyroid, BNP).",
            "Keep a log of your heart rate, BP readings, and when episodes start/stop.",
        ],
        "red_flags": [
            "Chest pain/pressure, fainting, sudden shortness of breath, or BP above 180/120 mmHg",
        ],
        "follow_up": "Have you checked your blood pressure or pulse rate today, and do you feel dizzy?",
    },
    {
        "id": "kidney_stone_uti_urgent",
        "name": "Kidney Stone / Urinary Tract Infection",
        "severity": "URGENT",
        "specialty": "nephrology",
        "patterns": [
            r"\bkidney pain\b", r"\bkidney stone\b", r"\bflank pain\b", r"\brenal\b",
            r"\bblood in urine\b", r"\bburning urination\b", r"\bfoamy urine\b",
            r"\bpainful urination\b", r"\bfrequent urination\b", r"\buti\b",
        ],
        "assessment": "Symptoms align with possible nephrolithiasis (kidney stone), urinary tract infection (UTI), or glomerular irritation needing prompt urinalysis.",
        "precautions": [
            "Drink steady sips of clean water (unless you have fluid restriction for known kidney/heart failure or cannot pass urine).",
            "Do NOT hold your urine; empty your bladder completely when needed.",
            "Avoid excessive NSAID painkillers until kidney function is checked; use a warm heating pad on the flank/lower belly for comfort.",
        ],
        "solutions": [
            "See a Nephrologist, Urologist, or Urgent Care doctor today for Urine Routine & Microscopy, urine culture, serum creatinine, and KUB/renal ultrasound.",
            "If a bacterial UTI is confirmed, complete the full prescribed antibiotic course; for stones, doctors may prescribe alpha-blockers (like tamsulosin) to help passage.",
        ],
        "red_flags": [
            "Fever/chills, inability to keep fluids down, or complete blockage of urine",
        ],
        "follow_up": "Is the pain one-sided in your lower back/flank radiating toward the groin, and do you have any fever?",
    },
    {
        "id": "gynecology_urgent",
        "name": "Gynecological Bleeding / Severe Pelvic Pain",
        "severity": "URGENT",
        "specialty": "gynecology",
        "patterns": [
            r"\bheavy vaginal bleeding\b", r"\bpelvic pain\b", r"\bovarian cyst\b",
            r"\bfibroid\b", r"\bsevere.*period cramps\b", r"\bvaginal bleeding\b",
            r"\bpregnant\b",
        ],
        "assessment": "Significant pelvic pain, abnormal uterine bleeding, or pregnancy-related symptoms warranting prompt Gynecological examination.",
        "precautions": [
            "Rest and use a warm compress on the lower abdomen for non-pregnancy menstrual cramps.",
            "Avoid vaginal douching, scented washes, or unprescribed hormonal pills.",
            "Track pad count, clot size, and last menstrual period (LMP) date for your doctor.",
        ],
        "solutions": [
            "Schedule a same-day Gynecologist visit for pelvic exam, urine/blood pregnancy test (if applicable), CBC (iron/hemoglobin), and pelvic ultrasound.",
            "Stay hydrated and replenish iron-rich foods if bleeding has been heavy.",
        ],
        "red_flags": [
            "Dizziness/fainting, soaking >1 pad/hour, fever with foul discharge, or positive pregnancy test with one-sided pain",
        ],
        "follow_up": "When was your last menstrual period, and is there any chance you could be pregnant?",
    },
    {
        "id": "dental_urgent",
        "name": "Dental Abscess / Severe Toothache",
        "severity": "URGENT",
        "specialty": "dentistry",
        "patterns": [
            r"\btoothache\b", r"\bswollen gums\b", r"\bdental abscess\b",
            r"\bfacial swelling\b", r"\bwisdom tooth\b", r"\bbroken tooth\b",
            r"\bknocked out tooth\b", r"\bjaw pain\b",
        ],
        "assessment": "Likely pulpitis, pericoronitis (impacted wisdom tooth), dental fracture, or localized periodontal/periapical abscess needing prompt dental intervention.",
        "precautions": [
            "Rinse gently with warm salt water (1/2 tsp salt in a glass of warm water) 3–4 times daily.",
            "Apply a cold compress on the outside cheek for 15 minutes at a time to ease swelling—do NOT place aspirin tablets directly on gums (causes chemical burn).",
            "If a permanent tooth was knocked out: hold it by the crown (not root), rinse gently in milk/saline, and store in milk while rushing to a dentist within 30–60 minutes.",
        ],
        "solutions": [
            "Visit a Dentist today for dental X-ray and definitive care (drainage, root canal therapy, extraction, or targeted antibiotics if spreading infection is present).",
            "Avoid very hot, cold, sugary, or hard crunchy foods on the affected side.",
        ],
        "red_flags": [
            "High fever, swelling spreading to eye or neck, or difficulty swallowing/opening mouth",
        ],
        "follow_up": "Do you notice gum swelling, pus/bad taste, or pain when biting down on that tooth?",
    },
    {
        "id": "dermatology_urgent",
        "name": "Acute Skin Burn / Infection / Spreading Rash",
        "severity": "URGENT",
        "specialty": "dermatology",
        "patterns": [
            r"\b(?<!minor\s)(?<!small\s)(?<!mild\s)burn\b", r"\bcellulitis\b", r"\bshingles\b", r"\bblister\b",
            r"\bpus\b", r"\bhives\b", r"\bboil\b", r"\babscess\b", r"\bspreading rash\b",
        ],
        "assessment": "Skin barrier injury, blistering eruption (such as burns or shingles), or bacterial skin infection needing timely dermatological care.",
        "precautions": [
            "Do NOT pop blisters or squeeze boils/abscesses—keep them clean and loosely covered with sterile non-stick gauze.",
            "Do NOT apply home remedies like toothpaste, turmeric paste, butter, or unprescribed steroid creams on suspected fungal/bacterial infections.",
            "Avoid scratching to prevent secondary bacterial infection.",
        ],
        "solutions": [
            "Consult a Dermatologist or physician today. Shingles works best with antivirals started within 72 hours; bacterial cellulitis/abscesses need targeted medical treatment.",
            "For minor burns, keep cool running water for 15–20 min initially and use sterile dressing.",
        ],
        "red_flags": [
            "Rapidly spreading redness/warmth, red streaks, fever, facial/eye blisters, or blisters covering a large area",
        ],
        "follow_up": "Is the rash painful or blistering on one side of the body, or is there warmth and pus?",
    },
    {
        "id": "high_fever_infection_urgent",
        "name": "High / Persistent Fever or Vector-Borne Risk",
        "severity": "URGENT",
        "specialty": "endocrinology",
        "patterns": [
            r"\bhigh fever\b", r"\bfever.*(102|103|104|high|days|not going)\b", r"\bburning up\b",
            r"\binfection\b", r"\bdengue\b", r"\bmalaria\b", r"\btyphoid\b",
        ],
        "assessment": "High-grade or persistent fever warrants clinical examination to rule out bacterial infection, dengue, malaria, or typhoid.",
        "precautions": [
            "Monitor temperature every 4–6 hours and hydrate with water, ORS, coconut water, or clear soups.",
            "Use lukewarm water sponging (not ice water) and wear light cotton clothes.",
            "Avoid ibuprofen/aspirin if dengue is possible (platelet bleeding risk); discuss paracetamol dosing with a doctor.",
        ],
        "solutions": [
            "Consult a physician today for CBC (platelets/WBC), malaria/dengue NS1 tests, or blood/urine cultures if fever exceeds 102°F or lasts >48–72 hours.",
        ],
        "red_flags": [
            "Confusion, stiff neck, bleeding gums/nose, severe abdominal pain, or rash with fever",
        ],
        "follow_up": "How high is your temperature, and how many days have you had the fever?",
    },
    {
        "id": "migraine_vertigo_urgent",
        "name": "Severe Headache / Migraine / Vertigo",
        "severity": "URGENT",
        "specialty": "neurology",
        "patterns": [
            r"\bsevere headache\b", r"\bmigraine\b", r"\bheadache.*(severe|bad|unbearable)\b",
            r"\bvertigo\b", r"\bdizziness\b", r"\bdizzy\b", r"\bfainting\b", r"\blightheaded\b",
            r"\btingling numbness\b",
        ],
        "assessment": "Acute migraine, vestibular vertigo, or syncope/orthostatic dizziness requiring medical evaluation to exclude secondary causes.",
        "precautions": [
            "Sit or lie down immediately in a quiet, darkened room to avoid falls if dizzy.",
            "Change positions slowly (sit on bed edge before standing) and stay hydrated.",
            "Avoid screens, bright glare, and loud noise until headache settles.",
        ],
        "solutions": [
            "Consult a Neurologist or primary doctor today for blood pressure/ear/neurological exam and targeted migraine or anti-vertigo therapy.",
        ],
        "red_flags": [
            "Sudden 'thunderclap' onset, fever with stiff neck, double vision, or slurred speech",
        ],
        "follow_up": "Did the headache or spinning start suddenly, and is it accompanied by nausea or light sensitivity?",
    },
    {
        "id": "gi_urgent",
        "name": "Abdominal Pain / Persistent Vomiting / Jaundice",
        "severity": "URGENT",
        "specialty": "gastroenterology",
        "patterns": [
            r"\babdominal pain\b", r"\bstomach pain\b", r"\bappendicitis\b",
            r"\bpersistent vomiting\b", r"\bvomiting.*(lot|nonstop|continuously)\b",
            r"\bdehydration\b", r"\bjaundice\b", r"\bgallstone\b",
        ],
        "assessment": "Acute abdominal pain, dehydration from persistent vomiting, or jaundice requires same-day medical workup (appendicitis, gallbladder, or liver inflammation).",
        "precautions": [
            "Do NOT take strong painkillers before a doctor examines your abdomen (they can mask surgical signs like appendicitis).",
            "Take small, frequent sips of Oral Rehydration Solution (ORS) every 5–10 minutes rather than gulping large amounts.",
            "Avoid oily, spicy, dairy, and alcohol-containing foods.",
        ],
        "solutions": [
            "See a Gastroenterologist or Urgent Care doctor today for abdominal palpation, Liver Function Tests (LFT), CBC, amylase/lipase, and abdominal ultrasound.",
        ],
        "red_flags": [
            "Pain localizing to lower-right abdomen with fever, inability to keep any fluids down for 12+ hours, or bloody vomit/stool",
        ],
        "follow_up": "Exactly which part of your stomach hurts (upper, lower right, or all over), and are you able to keep water down?",
    },
    {
        "id": "pulmonary_urgent",
        "name": "Asthma / Wheezing / Chest Congestion",
        "severity": "URGENT",
        "specialty": "pulmonology",
        "patterns": [
            r"\bwheezing\b", r"\basthma\b", r"\bpneumonia\b", r"\bbronchitis\b",
            r"\bpersistent cough\b",
        ],
        "assessment": "Lower respiratory airway inflammation or bronchospasm requiring prompt medical assessment.",
        "precautions": [
            "Avoid smoke, dust, cold air blasts, and strong perfumes/incense.",
            "Keep prescribed inhalers accessible and stay upright.",
        ],
        "solutions": [
            "Visit a Pulmonologist or physician today for lung auscultation, SpO2 check, peak flow/spirometry, or chest X-ray.",
        ],
        "red_flags": [
            "Worsening breathlessness at rest, rescue inhaler not helping, or bluish lips",
        ],
        "follow_up": "Do you hear whistling/wheezing when breathing out, or bring up yellow/green phlegm?",
    },
    {
        "id": "ent_ortho_urgent",
        "name": "Acute Ear / Eye / Joint / Back Nerve Pain",
        "severity": "URGENT",
        "specialty": "ent_eye",
        "patterns": [
            r"\bearache\b", r"\bear discharge\b", r"\bsudden hearing loss\b",
            r"\beye pain\b", r"\bblurred vision\b", r"\bnosebleed\b",
            r"\bswollen\b.*\b(joint|ankle|knee|wrist)\b", r"\bback pain.*(numb|leg|shoot|weak)\b",
            r"\bswelling\b",
        ],
        "assessment": "Localized ENT, ocular, or orthopedic/nerve inflammation needing timely specialist examination.",
        "precautions": [
            "For earache/discharge: keep the ear dry and do NOT insert cotton buds, oil, or unprescribed drops if eardrum perforation is possible.",
            "For joint sprain: follow R.I.C.E. (Rest, Ice wrapped in cloth 15 min, gentle Compression, Elevation).",
            "For back pain shooting down the leg: avoid heavy lifting or sudden twisting.",
        ],
        "solutions": [
            "Consult an ENT, Ophthalmologist, or Orthopedic doctor today for otoscopy, slit-lamp eye check, or X-ray/MRI as indicated.",
        ],
        "red_flags": [
            "Loss of vision, loss of bladder/bowel control with back pain, or inability to bear any weight",
        ],
        "follow_up": "Did this start after a fall/injury, and is there any fever or numbness?",
    },

    # ==================== LOW (MILD / SELF-CARE + ROUTINE FOLLOW-UP) ====================
    {
        "id": "mild_gynecology",
        "name": "Menstrual / Hormonal / Mild Vaginal Concern",
        "severity": "LOW",
        "specialty": "gynecology",
        "patterns": [
            r"\bperiod cramps\b", r"\bmissed period\b", r"\bpcos\b", r"\birregular periods?\b",
            r"\bvaginal discharge\b", r"\bvaginal itching\b", r"\bmenopause\b", r"\bhot flashes\b",
        ],
        "assessment": "Common gynecological concern (dysmenorrhea, cycle irregularity/PCOS, or mild vaginitis) suitable for scheduled OB-GYN care.",
        "precautions": [
            "Maintain gentle intimate hygiene with plain water—avoid harsh soaps, scented wipes, or douching.",
            "Wear breathable cotton underwear and avoid self-medicating antifungal/antibiotic creams repeatedly without diagnosis.",
        ],
        "solutions": [
            "For mild cramps: apply a warm heating pad to the lower belly, stay hydrated, and try gentle stretching.",
            "Book a Gynecologist visit for cycle tracking, hormone panel/thyroid check, or swab/ultrasound evaluation if persistent.",
        ],
        "red_flags": [
            "Heavy soaking bleeding, severe one-sided pelvic pain, fever, or missed period with pregnancy possibility",
        ],
        "follow_up": "How long have your cycles been irregular or symptomatic, and is there any odor or fever?",
    },
    {
        "id": "mild_dental",
        "name": "Mild Gum Sensitivity / Mouth Ulcer",
        "severity": "LOW",
        "specialty": "dentistry",
        "patterns": [
            r"\bbleeding gums\b", r"\bmouth ulcer\b", r"\btooth sensitivity\b", r"\bcavity\b", r"\bgingivitis\b",
        ],
        "assessment": "Mild oral mucosal irritation, gingivitis, or dentin sensitivity manageable with gentle oral hygiene and a routine dental check.",
        "precautions": [
            "Use an ultra-soft toothbrush and avoid spicy, acidic, or very hot/cold foods while mouth ulcers heal.",
            "Do NOT skip brushing near bleeding gums—brush gently along the gumline.",
        ],
        "solutions": [
            "Rinse with warm salt water twice daily; use desensitizing toothpaste if triggered by cold drinks.",
            "Schedule a routine Dentist cleaning/checkup if bleeding persists >1 week or ulcers last >14 days.",
        ],
        "red_flags": [
            "Spreading cheek/jaw swelling, throbbing pain keeping you awake, or fever",
        ],
        "follow_up": "How long have the mouth ulcers or bleeding gums been present?",
    },
    {
        "id": "mild_dermatology",
        "name": "Skin Rash / Fungal Patch / Eczema / Acne",
        "severity": "LOW",
        "specialty": "dermatology",
        "patterns": [
            r"\brash\b", r"\bskin irritation\b", r"\bitching\b", r"\bitchy\b",
            r"\beczema\b", r"\bringworm\b", r"\bfungal\b", r"\bacne\b", r"\bpimples\b",
            r"\bdandruff\b", r"\bhair fall\b", r"\ballergy\b", r"\bbruise\b", r"\bscratch\b",
            r"\bminor burn\b", r"\bsmall burn\b", r"\bcut\b",
        ],
        "assessment": "Localized dermatological issue (contact dermatitis, eczema, superficial fungal patch, acne, or mild allergy).",
        "precautions": [
            "Avoid scratching, harsh scented soaps, and sharing towels/clothes (especially for fungal/ringworm patches).",
            "Do NOT apply over-the-counter steroid creams onto undiagnosed rashes—steroids worsen fungal infections.",
        ],
        "solutions": [
            "Keep skin clean, dry (especially skin folds), and moisturized with fragrance-free emollient for dry eczema.",
            "For mild allergy itching, cool compresses or an oral non-drowsy antihistamine (per label/pharmacist) can help; see a Dermatologist if not improving in 5–7 days.",
        ],
        "red_flags": [
            "Lip/tongue/throat swelling, breathing trouble, blistering, oozing pus, or fever",
        ],
        "follow_up": "Where on your body is the rash located, and is it scaly, raised, or spreading?",
    },
    {
        "id": "mild_respiratory",
        "name": "Cough / Cold / Sore Throat / Sinus",
        "severity": "LOW",
        "specialty": "pulmonology",
        "patterns": [
            r"\bcough\b", r"\bcoughing\b", r"\bcold\b", r"\brunny nose\b",
            r"\bsore throat\b", r"\bsneezing\b", r"\bsinus\b", r"\bblocked nose\b", r"\bmucus cough\b",
        ],
        "assessment": "Mild upper respiratory viral symptoms (common cold, allergic rhinitis, or mild pharyngitis).",
        "precautions": [
            "Wash hands frequently, wear a mask around elderly/vulnerable family members, and avoid cold/dusty air.",
            "Do NOT take unnecessary antibiotics—colds are viral and antibiotics do not help.",
        ],
        "solutions": [
            "Rest well, drink warm fluids (ginger/honey water for adults, warm soup), do saline nasal sprays or steam inhalation, and gargle with warm salt water.",
            "Consult a doctor if symptoms worsen or last beyond 5–7 days.",
        ],
        "red_flags": [
            "Shortness of breath, chest pain, high fever >102°F, or coughing up blood",
        ],
        "follow_up": "How many days have you had the cough/cold, and do you have any fever?",
    },
    {
        "id": "mild_fever",
        "name": "Mild Fever / Body Heat",
        "severity": "LOW",
        "specialty": "endocrinology",
        "patterns": [
            r"\bmild fever\b", r"\bfever\b", r"\bchills\b", r"\bfeverish\b",
        ],
        "assessment": "Low-grade febrile response, commonly seen with early viral illness or mild inflammation.",
        "precautions": [
            "Rest, dress lightly, and avoid heavy physical exertion.",
            "Do NOT bundle up under heavy blankets if feverish; check temperature with a thermometer regularly.",
        ],
        "solutions": [
            "Drink plenty of water and oral fluids; eat light, easily digestible meals.",
            "Consult a doctor if fever rises above 102°F (38.9°C) or persists beyond 48 hours.",
        ],
        "red_flags": [
            "Fever >102°F, rash, severe headache/stiff neck, or persistent vomiting",
        ],
        "follow_up": "What is your thermometer reading right now, and since when did it start?",
    },
    {
        "id": "mild_gi",
        "name": "Mild Acidity / Nausea / Stomach Upset",
        "severity": "LOW",
        "specialty": "gastroenterology",
        "patterns": [
            r"\bnausea\b", r"\bvomiting\b", r"\bdiarrhea\b", r"\bacidity\b",
            r"\bheartburn\b", r"\bgas\b", r"\bindigestion\b", r"\bconstipation\b",
        ],
        "assessment": "Mild gastrointestinal upset (gastritis/acid reflux, mild gastroenteritis, or constipation).",
        "precautions": [
            "Avoid spicy, fried, caffeinated, and carbonated foods; do not lie flat within 2–3 hours after eating.",
            "Avoid street/unwashed food and ensure safe drinking water.",
        ],
        "solutions": [
            "Hydrate with ORS or buttermilk/rice water; eat bland foods (bananas, rice, toast, curd) in small portions.",
            "For constipation, increase dietary fiber and water; see a doctor if diarrhea/vomiting exceeds 48 hours.",
        ],
        "red_flags": [
            "Blood in stool/vomit, severe localized belly pain, high fever, or dry mouth/no urine",
        ],
        "follow_up": "How many episodes of vomiting or loose stools have you had today?",
    },
    {
        "id": "mild_ortho_general",
        "name": "Mild Body Ache / Muscle Pain / Fatigue / Thyroid",
        "severity": "LOW",
        "specialty": "orthopedics",
        "patterns": [
            r"\bfatigue\b", r"\btired\b", r"\bweakness\b", r"\bweak\b",
            r"\bbody ache\b", r"\bbody pain\b", r"\bmuscle pain\b", r"\bback pain\b",
            r"\bneck pain\b", r"\bjoint pain\b", r"\bthyroid\b", r"\banemia\b", r"\bgeneral unwellness\b",
        ],
        "assessment": "Mild musculoskeletal strain, generalized fatigue, or potential metabolic/nutritional deficiency (e.g., vitamin D, B12, iron, or thyroid).",
        "precautions": [
            "Maintain good posture, avoid sudden heavy lifting, and prioritize 7–8 hours of sleep.",
            "Do not overexert while feeling fatigued or dehydrated.",
        ],
        "solutions": [
            "Try gentle stretching, warm/cold compress on sore muscles, and balanced hydration/nutrition.",
            "If fatigue or joint pain lasts >2 weeks, visit a physician for CBC, Thyroid (TSH), Vitamin D, and B12 blood work.",
        ],
        "red_flags": [
            "Chest pain on exertion, leg numbness/weakness, unexplained weight loss, or high fever",
        ],
        "follow_up": "How long have you felt this pain or fatigue, and did it start after physical strain?",
    },
    {
        "id": "mild_ent_eye",
        "name": "Mild Red Eye / Sinus / Throat Irritation",
        "severity": "LOW",
        "specialty": "ent_eye",
        "patterns": [
            r"\bred eye\b", r"\bitchy eye\b", r"\bwatery eye\b", r"\bconjunctivitis\b",
            r"\btinnitus\b", r"\bring(ing)? in ears?\b",
        ],
        "assessment": "Mild ocular surface irritation/allergic conjunctivitis or mild ear ringing.",
        "precautions": [
            "Do NOT rub your eyes or share eye drops, towels, or pillowcases.",
            "Remove contact lenses immediately if eyes are red or irritated; avoid over-the-counter steroid eye drops without a doctor.",
        ],
        "solutions": [
            "Use preservative-free lubricating artificial tears and clean eyelids gently with sterile damp gauze.",
            "See an Eye/ENT specialist if discharge thickens, vision blurs, or ringing persists.",
        ],
        "red_flags": [
            "Severe eye pain, sudden vision blur, light sensitivity, or sudden hearing loss",
        ],
        "follow_up": "Is only one eye affected or both, and do you wear contact lenses?",
    },
]

# Carefully curated medical vocabulary for safe typo auto-correction
MEDICAL_VOCABULARY = [
    "chest", "tightness", "heart", "attack", "breathing", "breathe", "breathless",
    "palpitations", "cardiology", "stroke", "speech", "numbness", "paralysis",
    "seizure", "bleeding", "injury", "fracture", "unconscious", "allergy", "anaphylaxis",
    "fever", "vomiting", "headache", "migraine", "abdominal", "stomach", "dizziness",
    "dizzy", "fainting", "infection", "dehydration", "wheezing", "swelling", "jaundice",
    "asthma", "cough", "coughing", "throat", "fatigue", "weakness", "nausea",
    "diarrhea", "acidity", "rash", "itching", "hurting", "aching", "choking", "swollen",
    "giddy", "kidney", "urine", "urination", "pregnant", "pregnancy", "gynecology",
    "period", "pelvic", "vaginal", "toothache", "dental", "dentist", "gums", "abscess",
    "dermatology", "eczema", "ringworm", "fungal", "blister", "vertigo", "earache",
    "vision", "thyroid", "diabetes", "diabetic", "cholesterol", "appendicitis",
]

# Common valid English words that must NEVER be altered into similar medical terms (e.g. hear -> heart)
COMMON_ENGLISH_SAFE_WORDS = {
    "hear", "here", "head", "heat", "heal", "held", "help", "hard", "harm", "hand",
    "cold", "hold", "bold", "fold", "told", "gold", "sold", "work", "word", "warm",
    "walk", "talk", "back", "neck", "week", "feel", "felt", "feet", "foot", "food",
    "good", "mood", "pain", "rain", "main", "gain", "skin", "thin", "chin", "shin",
    "ache", "each", "make", "take", "wake", "cake", "face", "case", "base", "fast",
    "last", "past", "rest", "best", "test", "less", "mess", "miss", "kiss", "list",
    "lung", "long", "song", "ring", "king", "sing", "wing", "burn", "turn", "born",
    "horn", "corn", "worn", "tore", "sore", "more", "core", "door", "poor", "four",
    "hour", "your", "sour", "pour", "pure", "cure", "sure", "care", "dare", "rare",
    "wear", "tear", "fear", "near", "dear", "year", "gear", "bear", "pear", "side",
    "wide", "ride", "hide", "tide", "life", "wife", "line", "fine", "mine", "nine",
    "wine", "pine", "time", "mild", "wild", "child", "milk", "silk", "bill", "pill",
    "fill", "hill", "kill", "will", "till", "sick", "pick", "kick", "lick", "tick",
    "wick", "eyes", "ears", "nose", "lips", "arms", "legs", "toes", "knee", "heel",
    "home", "come", "some", "bone", "tone", "zone", "cone", "none", "done", "gone",
    "have", "give", "live", "five", "move", "love", "both", "with", "from", "that",
    "this", "they", "them", "then", "than", "when", "what", "where", "which", "while",
    "about", "after", "again", "since", "still", "night", "right", "light", "tight",
    "might", "sight", "fight", "water", "later", "never", "under", "other", "today",
    "sleep", "clean", "clear", "check", "start", "sharp", "short", "sweet", "heavy",
    "maybe", "daily", "often", "early", "first", "worse", "worst", "whole", "below",
    "above", "along", "around", "cannot", "could", "would", "should", "there", "their",
    "these", "those", "being", "having", "going", "doing", "using", "tried", "three",
    "times", "hours", "weeks", "month", "years", "blood", "urine", "heart", "mouth",
    "tooth", "teeth", "chest", "brain", "nerve", "liver", "cough", "fever", "joint",
}

TRANSLATIONS = {
    "en": {
        "EMERGENCY": "CRITICAL ALERT ({cats}): Immediate medical emergency care is required. Call 108 / 112 / 911 or go to the nearest ER now. Our medical staff has been notified via urgent alert.",
        "URGENT": "URGENT DOCTOR EVALUATION ({cats}): Your symptoms need same-day medical attention from a {specialist}. Follow the precautions below and seek ER care if red flags appear.",
        "LOW": "MILD / ROUTINE CONSULTATION ({cats}): Your symptoms currently appear mild and manageable with proper self-care. Consult a {specialist} if symptoms persist or worsen.",
        "VISUAL": "VISUAL SYMPTOM REVIEW: I received your uploaded image ({img}). Please also describe pain level, duration, fever, or itching so the right specialist can assess it accurately.",
        "INFO": "Hello, I am your CareConnect AI Triage Physician. Please describe your symptoms in detail—such as where it hurts, how long it has lasted, any fever, pregnancy status, or existing conditions (heart, kidney, diabetes)—so I can guide you with precautions, solutions, and specialist care.",
    },
    "hi": {
        "EMERGENCY": "गंभीर चेतावनी ({cats}): तुरंत आपातकालीन चिकित्सा सहायता आवश्यक है। कृपया 108 / 112 पर कॉल करें या नजदीकी अस्पताल जाएं। डॉक्टर को ईमेल अलर्ट भेजा गया है।",
        "URGENT": "त्वरित डॉक्टर जांच ({cats}): आज ही {specialist} से परामर्श लें। नीचे दी गई सावधानियां अपनाएं और गंभीर लक्षण दिखने पर तुरंत इमरजेंसी जाएं।",
        "LOW": "सामान्य लक्षण ({cats}): लक्षण हल्के प्रतीत होते हैं। आराम और सही देखभाल अपनाएं; सुधार न होने पर {specialist} से मिलें।",
        "VISUAL": "फोटो समीक्षा ({img}): आपकी फोटो प्राप्त हुई है। कृपया दर्द, सूजन, बुखार या अवधि के बारे में भी लिखें।",
        "INFO": "नमस्ते, मैं CareConnect AI डॉक्टर ट्रायज सहायक हूँ। कृपया अपने लक्षण विस्तार से बताएं (दर्द कहाँ है, कितने दिनों से है, बुखार या पुरानी बीमारी) ताकि मैं सही सावधानियाँ और समाधान बता सकूँ।",
    },
    "te": {
        "EMERGENCY": "అత్యవసర హెచ్చరిక ({cats}): వెంటనే అత్యవసర వైద్య సహాయం అవసరం. దయచేసి 108 / 112 కు కాల్ చేయండి లేదా సమీప ఆసుపత్రికి వెళ్ళండి. వైద్య బృందానికి అలర్ట్ పంపబడింది.",
        "URGENT": "తక్షణ డాక్టర్ పరీక్ష ({cats}): ఈ రోజే {specialist} ను సంప్రదించండి. కింది జాగ్రత్తలు పాటించండి మరియు తీవ్ర లక్షణాలు ఉంటే వెంటనే ఎమర్జెన్సీకి వెళ్ళండి.",
        "LOW": "స్వల్ప లక్షణాలు ({cats}): ప్రస్తుతానికి లక్షణాలు తేలికపాటివిగా ఉన్నాయి. విశ్రాంతి మరియు జాగ్రత్తలు తీసుకోండి; తగ్గకపోతే {specialist} ను కలవండి.",
        "VISUAL": "ఫోటో పరిశీలన ({img}): మీ ఫోటో అందింది. దయచేసి నొప్పి, వాపు లేదా జ్వరం వివరాలను కూడా తెలియజేయండి.",
        "INFO": "నమస్కారం, నేను CareConnect AI ట్రయేజ్ డాక్టర్ సహాయకుడిని. మీ సమస్యను వివరంగా చెప్పండి (నొప్పి ఎక్కడ ఉంది, ఎన్ని రోజులుగా ఉంది, జ్వరం లేదా ఇతర ఆరోగ్య సమస్యలు) — తగిన జాగ్రత్తలు మరియు పరిష్కారాలు అందిస్తాను.",
    },
    "ta": {
        "EMERGENCY": "அவசர எச்சரிக்கை ({cats}): உடனடி அவசர மருத்துவ உதவி தேவை. 108 / 112 ஐ அழைக்கவும் அல்லது அருகிலுள்ள மருத்துவமனைக்குச் செல்லவும். மருத்துவக் குழுவிற்கு தகவல் அனுப்பப்பட்டுள்ளது.",
        "URGENT": "உடனடி மருத்துவர் ஆலோசனை ({cats}): இன்றே {specialist} மருத்துவரை அணுகவும். கீழே உள்ள முன்னெச்சரிக்கைகளைப் பின்பற்றவும்.",
        "LOW": "லேசான அறிகுறிகள் ({cats}): அறிகுறிகள் லேசானவை. ஓய்வு மற்றும் வீட்டுப் பராமரிப்பைப் பின்பற்றவும்; தொடர்ந்தால் {specialist} மருத்துவரைப் பார்க்கவும்.",
        "VISUAL": "புகைப்பட ஆய்வு ({img}): உங்கள் புகைப்படம் பெறப்பட்டது. வலி, வீக்கம் அல்லது காய்ச்சல் குறித்தும் விவரிக்கவும்.",
        "INFO": "வணக்கம், நான் CareConnect AI மருத்துவர் உதவியாளர். உங்கள் அறிகுறிகளை விரிவாகக் கூறுங்கள் (வலி எங்கே, எத்தனை நாட்களாக உள்ளது, காய்ச்சல் உள்ளதா) — சரியான முன்னெச்சரிக்கைகள் மற்றும் தீர்வுகளை வழங்குகிறேன்.",
    },
}
