# CareConnect AI — Hospital Patient Portal & Multi-Specialty Triage

**CareConnect AI** is a full-stack medical triage web application built with **Python Flask**, **SQLite patient registration/login**, a **12-specialty clinical NLP engine**, **Amazon Bedrock** (zero-credit fallback), **24x7 emergency helpline numbers**, and **severe-only SMTP hospital email escalation**.

---

## Core Capabilities
- **Mandatory Patient Login & Registration Gate:** Patients sign in or register with full name, mobile number, age, gender, state, district, blood group, and emergency contact before accessing triage. Registered identity and phone details are attached to hospital emergency alerts so staff can identify and call the patient immediately.
- **12 Medical Specialties:** Cardiology, Nephrology & Urology, Gynecology & Obstetrics, Dermatology, Dentistry, Pulmonology, Neurology, Gastroenterology, Orthopedics & Trauma, ENT & Ophthalmology, and Endocrinology & General Medicine.
- **Precautions, Solutions & Red Flags:** Provides doctor-style clinical assessment, immediate precautions (do's & avoid), practical solutions, and ER warning signs.
- **Severe-Only Hospital SMTP Alerts:** Emails are dispatched **only** for severe (`EMERGENCY`) problems—small (`LOW`) and moderate (`URGENT`) issues never trigger hospital emails.
- **Emergency Call Helplines:** Built-in clickable `tel:` emergency numbers (`108` Ambulance, `112` National Emergency, `102` Maternity, `104` Medical Helpline, `14416` Tele-MANAS, `911`).

---

## Run Locally
```powershell
cd d:\careconnect-ai-triage
.\venv\Scripts\python.exe app.py
```
Open **`http://127.0.0.1:5000`** in your browser.
*(Optional in `.env`: set `HOSPITAL_EMERGENCY_PHONE=+91-...` to show your own hospital emergency desk number at the top of the helpline list.)*

## Run Tests
```powershell
cd d:\careconnect-ai-triage
.\venv\Scripts\python.exe -m unittest discover -s tests -v
```
