import re
from difflib import get_close_matches
from clinical_kb import (
    SPECIALTIES,
    EMERGENCY_HELPLINES,
    EVERYDAY_SYNONYMS,
    CLINICAL_CONDITIONS,
    MEDICAL_VOCABULARY,
    COMMON_ENGLISH_SAFE_WORDS,
    TRANSLATIONS,
)

SEVERITY_RANK = {"EMERGENCY": 3, "URGENT": 2, "LOW": 1, "INFO_NEEDED": 0}

STICKY_MODIFIER_PATTERNS = [
    (r"\bpregnant\b", "pregnant"),
    (r"\bpregnancy\b", "pregnant"),
    (r"\bdiabet(ic|es)\b", "diabetic"),
    (r"\bheart (patient|disease)\b", "heart disease"),
    (r"\bkidney (patient|disease)\b", "kidney disease"),
    (r"\basthma\b", "asthma"),
]


def correct_spelling(text: str) -> tuple[str, list]:
    """Safely auto-corrects misspelled medical words without altering valid common English words."""
    words = text.split()
    corrected_words = []
    corrections_made = []

    for word in words:
        if (
            len(word) >= 5
            and word not in MEDICAL_VOCABULARY
            and word not in COMMON_ENGLISH_SAFE_WORDS
        ):
            matches = get_close_matches(word, MEDICAL_VOCABULARY, n=1, cutoff=0.80)
            if matches and matches[0] != word:
                corrected_words.append(matches[0])
                pair = f"{word} -> {matches[0]}"
                if pair not in corrections_made:
                    corrections_made.append(pair)
                continue
        elif (
            len(word) == 4
            and word not in MEDICAL_VOCABULARY
            and word not in COMMON_ENGLISH_SAFE_WORDS
        ):
            # Strict cutoff for 4-letter typos like 'hart' -> 'heart' or 'puss' -> 'pus'
            matches = get_close_matches(word, [w for w in MEDICAL_VOCABULARY if len(w) <= 6], n=1, cutoff=0.88)
            if matches and matches[0] != word:
                corrected_words.append(matches[0])
                pair = f"{word} -> {matches[0]}"
                if pair not in corrections_made:
                    corrections_made.append(pair)
                continue
        corrected_words.append(word)

    return " ".join(corrected_words), corrections_made


def strip_negated_phrases(text: str) -> str:
    """Removes explicitly negated symptom clauses so 'no chest pain' does not trigger an alert."""
    neg_patterns = [
        r"\b(?:do not|don't|does not|doesn't|did not|didn't)\s+(?:have|having|feel|feeling|experiencing|notice|noticed)\s+(?:any\s+)?(?:[a-z0-9']+\s+){0,3}[a-z0-9']+",
        r"\b(?:no|without|denies|denied|free of)\s+(?:any\s+)?(?:[a-z0-9']+\s+){0,3}[a-z0-9']+",
        r"\bnot\s+(?:having|experiencing|feeling)\s+(?:any\s+)?(?:[a-z0-9']+\s+){0,3}[a-z0-9']+",
    ]
    cleaned = text
    for pat in neg_patterns:
        cleaned = re.sub(pat, " ", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def normalize_everyday_language(text: str) -> tuple[str, list]:
    """Normalizes punctuation, applies safe spelling correction, maps casual terms, and strips negations."""
    cleaned = text.lower().strip()
    cleaned = re.sub(r"[^\w\s']", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned)
    corrected, corrections = correct_spelling(cleaned)

    for pattern, clinical_term in EVERYDAY_SYNONYMS.items():
        corrected = re.sub(pattern, clinical_term, corrected)

    positive_clinical_text = strip_negated_phrases(corrected)
    return positive_clinical_text, corrections


def _extract_history_context(conversation_history: list | None, current_clinical_text: str) -> tuple[str, list[str]]:
    """Extracts sticky medical modifiers (e.g., pregnancy, diabetes) and prior symptom context when needed."""
    if not conversation_history:
        return current_clinical_text, []

    patient_msgs = [
        m.get("content", "")
        for m in conversation_history
        if m.get("role") == "patient" and m.get("content")
    ]
    if not patient_msgs:
        return current_clinical_text, []

    recent_text = " ".join(patient_msgs[-3:]).lower()
    sticky_tags = []
    for pat, tag in STICKY_MODIFIER_PATTERNS:
        if re.search(pat, recent_text) and tag not in current_clinical_text:
            sticky_tags.append(tag)

    augmented = f"{current_clinical_text} {' '.join(sticky_tags)}".strip()
    return augmented, sticky_tags


def _match_conditions(clinical_text: str) -> list[dict]:
    """Matches clinical text against all structured condition rules."""
    matches = []
    seen_ids = set()
    for cond in CLINICAL_CONDITIONS:
        for pattern in cond["patterns"]:
            if re.search(pattern, clinical_text):
                if cond["id"] not in seen_ids:
                    seen_ids.add(cond["id"])
                    matches.append(cond)
                break
    return matches


def _dedupe_list(items: list[str], limit: int = 6) -> list[str]:
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
        if len(result) >= limit:
            break
    return result


def _format_doctor_guidance(
    headline: str,
    specialist_label: str,
    assessment: str,
    precautions: list[str],
    solutions: list[str],
    red_flags: list[str],
    follow_up: str,
    corrections: list[str],
) -> str:
    """Formats a clear, readable doctor-style consultation message for text & TTS."""
    lines = [headline, f"Recommended Specialist: {specialist_label}"]
    if assessment:
        lines.append(f"Clinical Assessment: {assessment}")
    if precautions:
        lines.append("Precautions: " + " | ".join(precautions[:4]))
    if solutions:
        lines.append("Solutions & Next Steps: " + " | ".join(solutions[:4]))
    if red_flags:
        lines.append("When to Rush to ER: " + " | ".join(red_flags[:3]))
    if follow_up:
        lines.append(f"Doctor's Follow-Up: {follow_up}")
    if corrections:
        lines.append(f"(Auto-corrected: {', '.join(corrections)})")
    return "\n".join(lines)


def analyze_symptoms(
    user_input: str,
    has_image: bool = False,
    image_filename: str = "",
    language: str = "en",
    conversation_history: list | None = None,
    specialty_hint: str = "auto",
    patient_profile: dict | None = None,
) -> dict:
    """Analyzes multi-specialty patient descriptions with negation handling, safe typo repair, precautions & solutions."""
    lang = language if language in TRANSLATIONS else "en"
    clinical_text, corrections = normalize_everyday_language(f"{user_input} {image_filename}".strip())

    # Only inject pregnancy modifier when symptoms could interact with pregnancy (never override mild cold/skin)
    is_pregnant_profile = bool(
        patient_profile and (
            patient_profile.get("pregnant")
            or re.search(r"\bpregnant\b", str(patient_profile.get("conditions", "")).lower())
        )
    )
    if is_pregnant_profile and re.search(
        r"\b(bleeding|blood|cramp|pelvic|stomach pain|abdominal|blurred vision|swelling|seizure|water broke|movement)\b",
        clinical_text,
    ):
        if "pregnant" not in clinical_text:
            clinical_text = f"{clinical_text} pregnant".strip()

    augmented_text, sticky_tags = _extract_history_context(conversation_history, clinical_text)

    matched = _match_conditions(augmented_text)

    # If current turn is a short follow-up (e.g., "yes and since 3 days") with no match yet,
    # check combined text with the immediately preceding patient turn.
    if not matched and conversation_history and user_input.strip():
        patient_msgs = [m.get("content", "") for m in conversation_history if m.get("role") == "patient"]
        if patient_msgs:
            prev_norm, _ = normalize_everyday_language(patient_msgs[-1])
            matched = _match_conditions(f"{prev_norm} {augmented_text}".strip())

    if matched:
        highest_rank = max(SEVERITY_RANK[m["severity"]] for m in matched)
        top_severity = next(k for k, v in SEVERITY_RANK.items() if v == highest_rank)

        # Keep categories ordered from highest severity down so primary issues come first
        ordered_matches = sorted(matched, key=lambda m: SEVERITY_RANK[m["severity"]], reverse=True)
        top_matches = [m for m in ordered_matches if SEVERITY_RANK[m["severity"]] == highest_rank]
        matched_categories = [m["name"] for m in ordered_matches]

        # Specialty resolution: top condition's specialty, honoring specialty_hint if tied
        primary_spec_id = top_matches[0]["specialty"]
        if specialty_hint in SPECIALTIES and specialty_hint != "auto":
            for m in top_matches:
                if m["specialty"] == specialty_hint:
                    primary_spec_id = specialty_hint
                    break

        primary_specialty = SPECIALTIES.get(primary_spec_id, SPECIALTIES["auto"])
        all_specialty_ids = []
        for m in ordered_matches:
            if m["specialty"] not in all_specialty_ids:
                all_specialty_ids.append(m["specialty"])
        all_specialties = [SPECIALTIES[sid] for sid in all_specialty_ids if sid in SPECIALTIES]

        assessments = _dedupe_list([m["assessment"] for m in ordered_matches], limit=2)
        precautions = _dedupe_list([p for m in ordered_matches for p in m["precautions"]], limit=5)
        solutions = _dedupe_list([s for m in ordered_matches for s in m["solutions"]], limit=5)
        red_flags = _dedupe_list([r for m in ordered_matches for r in m["red_flags"]], limit=4)
        follow_up = ordered_matches[0]["follow_up"]

        cats_str = ", ".join(matched_categories[:3])
        headline = TRANSLATIONS[lang][top_severity].format(
            cats=cats_str,
            specialist=primary_specialty["doctor_title"],
        )
        assessment_text = " ".join(assessments)
        fallback_guidance = _format_doctor_guidance(
            headline=headline,
            specialist_label=f"{primary_specialty['icon']} {primary_specialty['name']} ({primary_specialty['doctor_title']})",
            assessment=assessment_text,
            precautions=precautions,
            solutions=solutions,
            red_flags=red_flags,
            follow_up=follow_up,
            corrections=corrections,
        )

        return {
            "severity": top_severity,
            "is_emergency": top_severity == "EMERGENCY",
            "matched_categories": matched_categories,
            "primary_specialty": primary_specialty,
            "all_specialties": all_specialties,
            "assessment": assessment_text,
            "precautions": precautions,
            "solutions": solutions,
            "red_flags": red_flags,
            "follow_up": follow_up,
            "emergency_helplines": EMERGENCY_HELPLINES if top_severity in ("EMERGENCY", "URGENT") else [],
            "sticky_context": sticky_tags,
            "spelling_corrections": corrections,
            "fallback_guidance": fallback_guidance,
        }

    # Image-only or visual symptom submission
    if has_image:
        spec = SPECIALTIES.get(specialty_hint, SPECIALTIES["dermatology"])
        if specialty_hint == "auto":
            spec = SPECIALTIES["dermatology"]
        headline = TRANSLATIONS[lang]["VISUAL"].format(img=image_filename or "symptom photo")
        precautions = [
            "Keep the affected area clean and dry; avoid squeezing, scratching, or applying unverified home pastes.",
            "Do not start prescription-strength antibiotic or steroid creams without a doctor's review.",
        ]
        solutions = [
            f"Consult a {spec['doctor_title']} for direct visual/physical examination.",
            "Type additional details such as pain level, itching, duration, and any fever.",
        ]
        red_flags = [
            "Rapidly spreading redness/swelling, pus, fever, severe pain, or breathing/swallowing difficulty",
        ]
        follow_up = "When did this appear, and is it painful, itchy, warm, or spreading?"
        return {
            "severity": "URGENT",
            "is_emergency": False,
            "matched_categories": ["Visual Symptom Review"],
            "primary_specialty": spec,
            "all_specialties": [spec],
            "assessment": "Uploaded image requires symptom context (duration, pain, fever, or location) alongside clinical inspection.",
            "precautions": precautions,
            "solutions": solutions,
            "red_flags": red_flags,
            "follow_up": follow_up,
            "sticky_context": sticky_tags,
            "spelling_corrections": corrections,
            "fallback_guidance": _format_doctor_guidance(
                headline=headline,
                specialist_label=f"{spec['icon']} {spec['name']} ({spec['doctor_title']})",
                assessment="Uploaded image received for visual symptom triage.",
                precautions=precautions,
                solutions=solutions,
                red_flags=red_flags,
                follow_up=follow_up,
                corrections=corrections,
            ),
        }

    # Needs more details
    spec = SPECIALTIES.get(specialty_hint, SPECIALTIES["auto"])
    info_text = TRANSLATIONS[lang]["INFO"]
    return {
        "severity": "INFO_NEEDED",
        "is_emergency": False,
        "matched_categories": [],
        "primary_specialty": spec,
        "all_specialties": [spec],
        "assessment": "Insufficient symptom detail to classify clinical urgency yet.",
        "precautions": [
            "If you experience sudden chest pain, trouble breathing, heavy bleeding, or fainting, seek emergency care immediately.",
        ],
        "solutions": [
            "Share your main symptom (e.g., heart/chest pain, kidney/urine pain, toothache, skin rash, period/pregnancy issue), its duration, and severity.",
        ],
        "red_flags": [],
        "follow_up": "What specific symptoms are bothering you right now, and how long have they lasted?",
        "sticky_context": sticky_tags,
        "spelling_corrections": corrections,
        "fallback_guidance": info_text,
    }
