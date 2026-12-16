import os
import html
import smtplib
from datetime import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def send_emergency_alert(
    patient_message: str,
    categories: list,
    session_id: str,
    severity: str = "EMERGENCY",
    specialty_name: str = "",
    precautions: list | None = None,
    patient_profile: dict | None = None,
) -> dict:
    """Sends an automated HTML + plain-text email alert via SMTP ONLY for severe (EMERGENCY) cases."""
    if severity != "EMERGENCY":
        return {
            "alert_sent": False,
            "status": "No email sent (SMTP alerts trigger only for severe emergency conditions).",
        }

    smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com").strip()
    smtp_port = int(os.getenv("SMTP_PORT", 587))
    sender_email = os.getenv("SMTP_EMAIL", "").strip()
    sender_password = os.getenv("SMTP_PASSWORD", "").strip()
    raw_staff_email = os.getenv("STAFF_ALERT_EMAIL", "").strip() or sender_email

    recipients = [addr.strip() for addr in raw_staff_email.split(",") if addr.strip()]

    if not sender_email or not sender_password or sender_email == "your_email@gmail.com" or not recipients:
        return {
            "alert_sent": False,
            "status": "Simulated Alert (Configure SMTP_EMAIL & SMTP_PASSWORD in .env for live emails)",
        }

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    category_str = ", ".join(categories) if categories else "Critical Condition"
    spec_str = specialty_name or "Emergency / General Triage"
    sev_label = "SEVERE EMERGENCY"

    profile = patient_profile or {}
    patient_name = str(profile.get("full_name") or profile.get("name") or "Not provided").strip()
    patient_mobile = str(profile.get("mobile") or profile.get("phone") or "Not provided").strip()
    patient_email = str(profile.get("email") or "Not provided").strip()
    patient_age = str(profile.get("age") or "Not provided").strip()
    patient_gender = str(profile.get("gender") or profile.get("sex") or "Not provided").strip()
    patient_state = str(profile.get("state") or "Not provided").strip()
    patient_district = str(profile.get("district") or "Not provided").strip()
    patient_city = str(profile.get("city_address") or "").strip()
    patient_blood = str(profile.get("blood_group") or "Not specified").strip()
    patient_emg_contact = str(profile.get("emergency_contact") or "Not provided").strip()
    patient_conditions = str(profile.get("known_conditions") or profile.get("conditions") or "None reported").strip()

    location_str = f"{patient_district}, {patient_state}" + (f" ({patient_city})" if patient_city else "")
    precautions_list = precautions or []
    precautions_text = "\n".join(f"  - {p}" for p in precautions_list[:4]) or "  - Immediate clinical review required"

    msg = MIMEMultipart("alternative")
    msg["From"] = sender_email
    msg["To"] = ", ".join(recipients)
    msg["Subject"] = f"[{sev_label}] {patient_name} ({patient_mobile}) — {spec_str}: {category_str}"

    plain_body = (
        f"CareConnect AI Automated Severe Emergency Notification\n"
        f"{'=' * 58}\n"
        f"Timestamp         : {timestamp}\n"
        f"Session ID        : {session_id}\n"
        f"Severity Level    : {sev_label}\n"
        f"Specialist Dept   : {spec_str}\n"
        f"Detected Issue(s) : {category_str}\n\n"
        f"Registered Patient Identification:\n"
        f"  Full Name         : {patient_name}\n"
        f"  Mobile Number     : {patient_mobile}\n"
        f"  Emergency Contact : {patient_emg_contact}\n"
        f"  Email             : {patient_email}\n"
        f"  Age / Gender      : {patient_age} / {patient_gender}\n"
        f"  Blood Group       : {patient_blood}\n"
        f"  District / State  : {location_str}\n"
        f"  Known History     : {patient_conditions}\n\n"
        f"Patient Reported Symptoms:\n\"{patient_message}\"\n\n"
        f"Advised Immediate Precautions:\n{precautions_text}\n\n"
        f"Action Required: Contact patient immediately on {patient_mobile} and dispatch emergency care."
    )

    precautions_html = "".join(
        f"<li>{html.escape(p)}</li>" for p in precautions_list[:4]
    ) or "<li>Immediate clinical review required</li>"

    tel_href = "".join(ch for ch in patient_mobile if ch.isdigit() or ch == "+")
    mobile_html = (
        f'<a href="tel:{html.escape(tel_href)}" style="color:#b91c1c;font-weight:700;">{html.escape(patient_mobile)}</a>'
        if tel_href else html.escape(patient_mobile)
    )

    html_body = f"""
    <html>
      <body style="font-family:Segoe UI,Arial,sans-serif;background:#f8fafc;padding:18px;color:#0f172a;">
        <div style="max-width:650px;margin:auto;background:#ffffff;border:1px solid #e2e8f0;border-radius:12px;overflow:hidden;">
          <div style="background:#dc2626;color:#ffffff;padding:14px 20px;">
            <h2 style="margin:0;font-size:18px;">CareConnect AI — {sev_label}</h2>
            <p style="margin:4px 0 0;font-size:13px;opacity:0.95;">{html.escape(spec_str)} | {html.escape(timestamp)}</p>
          </div>
          <div style="padding:18px 20px;line-height:1.55;font-size:14px;">
            <p><strong>Detected Condition(s):</strong> {html.escape(category_str)}</p>
            <p><strong>Session ID:</strong> {html.escape(session_id)}</p>
            <div style="background:#f1f5f9;padding:12px 14px;border-radius:8px;margin:12px 0;">
              <strong>Registered Patient Details:</strong><br>
              <strong>Name:</strong> {html.escape(patient_name)} &nbsp;|&nbsp;
              <strong>Age / Gender:</strong> {html.escape(patient_age)} / {html.escape(patient_gender)} &nbsp;|&nbsp;
              <strong>Blood Group:</strong> {html.escape(patient_blood)}<br>
              <strong>Mobile (Call Now):</strong> {mobile_html} &nbsp;|&nbsp;
              <strong>Emergency Contact:</strong> {html.escape(patient_emg_contact)}<br>
              <strong>Location:</strong> {html.escape(location_str)}<br>
              <strong>Email:</strong> {html.escape(patient_email)}<br>
              <strong>Medical History:</strong> {html.escape(patient_conditions)}
            </div>
            <div style="background:#fef2f2;border-left:4px solid #dc2626;padding:10px 14px;border-radius:6px;margin:12px 0;">
              <strong>Patient Symptom Report:</strong><br>
              {html.escape(patient_message)}
            </div>
            <p style="margin-bottom:6px;"><strong>Immediate Precautions Given to Patient:</strong></p>
            <ul style="margin-top:0;padding-left:18px;">{precautions_html}</ul>
          </div>
        </div>
      </body>
    </html>
    """

    msg.attach(MIMEText(plain_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    try:
        if smtp_port == 465:
            with smtplib.SMTP_SSL(smtp_server, smtp_port, timeout=12) as server:
                server.login(sender_email, sender_password)
                server.send_message(msg)
        else:
            with smtplib.SMTP(smtp_server, smtp_port, timeout=12) as server:
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(sender_email, sender_password)
                server.send_message(msg)
        return {
            "alert_sent": True,
            "status": f"Severe emergency alert sent to hospital ({', '.join(recipients)}) with patient contact ({patient_mobile})",
        }
    except Exception as e:
        return {
            "alert_sent": False,
            "status": f"Alert logged locally (SMTP error: {str(e)})",
        }
