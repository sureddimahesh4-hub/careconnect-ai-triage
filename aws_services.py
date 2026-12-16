import os
import json
import boto3
from botocore.exceptions import ClientError, NoCredentialsError, BotoCoreError
from triage_engine import analyze_symptoms

AWS_CALL_COUNT = 0


def _get_boto3_client(service_name: str):
    max_calls = int(os.getenv("MAX_AWS_CALLS", 5))
    if AWS_CALL_COUNT >= max_calls:
        return None

    region = os.getenv("AWS_REGION", "us-east-1")
    access_key = os.getenv("AWS_ACCESS_KEY_ID", "").strip()
    secret_key = os.getenv("AWS_SECRET_ACCESS_KEY", "").strip()
    session_token = os.getenv("AWS_SESSION_TOKEN", "").strip()

    if not access_key or not secret_key or access_key == "your_access_key_here":
        return None

    kwargs = {
        "service_name": service_name,
        "region_name": region,
        "aws_access_key_id": access_key,
        "aws_secret_access_key": secret_key,
    }
    if session_token:
        kwargs["aws_session_token"] = session_token

    return boto3.client(**kwargs)


def _format_history_snippet(conversation_history: list | None) -> str:
    if not conversation_history:
        return "None"
    recent = conversation_history[-4:]
    return " | ".join(f"{m.get('role', 'user')}: {m.get('content', '')[:120]}" for m in recent)


def _invoke_bedrock_text(client, model_id: str, prompt: str) -> str:
    """Invokes Bedrock via Converse API (model-agnostic) with Titan invoke_model fallback."""
    try:
        response = client.converse(
            modelId=model_id,
            messages=[{"role": "user", "content": [{"text": prompt}]}],
            inferenceConfig={"maxTokens": 320, "temperature": 0.3},
        )
        content_blocks = response["output"]["message"]["content"]
        text_parts = [block["text"] for block in content_blocks if "text" in block]
        if text_parts:
            return "\n".join(text_parts).strip()
    except (ClientError, KeyError, AttributeError):
        pass

    body = json.dumps({
        "inputText": prompt,
        "textGenerationConfig": {"maxTokenCount": 320, "temperature": 0.3},
    })
    response = client.invoke_model(modelId=model_id, body=body)
    response_body = json.loads(response["body"].read())
    return response_body["results"][0]["outputText"].strip()


def generate_medical_guidance(
    user_input: str,
    conversation_history: list,
    session_id: str,
    has_image: bool = False,
    image_filename: str = "",
    language: str = "en",
    specialty_hint: str = "auto",
    patient_profile: dict | None = None,
) -> dict:
    """Combines multi-specialty clinical triage with AWS Bedrock (0-credit safe fallback)."""
    global AWS_CALL_COUNT
    triage_result = analyze_symptoms(
        user_input=user_input,
        has_image=has_image,
        image_filename=image_filename,
        language=language,
        conversation_history=conversation_history,
        specialty_hint=specialty_hint,
        patient_profile=patient_profile,
    )

    client = _get_boto3_client("bedrock-runtime")
    model_id = os.getenv("BEDROCK_MODEL_ID", "amazon.titan-text-lite-v1").strip()

    if not client:
        return {
            **triage_result,
            "response_text": triage_result["fallback_guidance"],
            "source": "Multi-Specialty Clinical Doctor Engine (0 AWS Credits Used)",
            "lex_intent": None,
        }

    lang_names = {"en": "English", "hi": "Hindi", "te": "Telugu", "ta": "Tamil"}
    target_lang = lang_names.get(language, "English")
    specialist_name = triage_result["primary_specialty"]["doctor_title"]
    history_text = _format_history_snippet(conversation_history)

    prompt = (
        f"You are CareConnect AI, a compassionate, thorough triage doctor. Reply in {target_lang} (120-180 words). "
        f"Provide: (1) Brief Assessment, (2) Immediate Precautions (do's & avoid), (3) Practical Solutions & Next Steps, "
        f"and (4) Warning Red Flags.\n"
        f"Urgency: {triage_result['severity']} | Specialist: {specialist_name}\n"
        f"Matched Categories: {', '.join(triage_result['matched_categories']) or 'General Assessment'}\n"
        f"Baseline Precautions: {'; '.join(triage_result['precautions'][:3])}\n"
        f"Recent Context: {history_text}\n"
        f"Patient Message: {user_input}\n"
        f"Doctor Response:"
    )

    try:
        AWS_CALL_COUNT += 1
        ai_text = _invoke_bedrock_text(client, model_id, prompt)
        return {
            **triage_result,
            "response_text": ai_text,
            "source": f"Amazon Bedrock ({model_id}) [Call {AWS_CALL_COUNT}/{os.getenv('MAX_AWS_CALLS', 5)}]",
            "lex_intent": None,
        }
    except (ClientError, NoCredentialsError, BotoCoreError, KeyError) as e:
        return {
            **triage_result,
            "response_text": triage_result["fallback_guidance"],
            "source": f"Multi-Specialty Clinical Doctor Engine (AWS Bypassed: {type(e).__name__})",
            "lex_intent": None,
        }
