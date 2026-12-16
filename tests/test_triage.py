import os
import tempfile
import unittest
from unittest.mock import patch, MagicMock

# Isolate test database before importing app
_TEST_DB_DIR = tempfile.TemporaryDirectory()
os.environ["CARECONNECT_DB_PATH"] = os.path.join(_TEST_DB_DIR.name, "test_users.db")

from triage_engine import analyze_symptoms  # noqa: E402
from alert_service import send_emergency_alert  # noqa: E402
from auth_db import init_db  # noqa: E402
from app import app  # noqa: E402


class TestCareConnectTriage(unittest.TestCase):
    def setUp(self):
        if os.path.exists(os.environ["CARECONNECT_DB_PATH"]):
            os.remove(os.environ["CARECONNECT_DB_PATH"])
        init_db()
        self.client = app.test_client()

    def _register_and_login(self, mobile="9876543210"):
        res = self.client.post(
            "/register",
            json={
                "full_name": "Ravi Kumar",
                "mobile": mobile,
                "email": "ravi@example.com",
                "password": "password123",
                "age": "34",
                "gender": "Male",
                "state": "Andhra Pradesh",
                "district": "Visakhapatnam",
                "city_address": "MVP Colony",
                "blood_group": "O+",
                "known_conditions": "Heart problem, Asthma",
                "emergency_contact": "9123456789",
            },
        )
        self.assertEqual(res.status_code, 200)
        return res.get_json()["user"]

    def test_auth_required_before_chat(self):
        res = self.client.post("/chat", json={"message": "I have mild fever"})
        self.assertEqual(res.status_code, 401)

    def test_register_duplicate_and_login(self):
        self._register_and_login("9876543210")
        dup = self.client.post(
            "/register",
            json={
                "full_name": "Ravi Duplicate",
                "mobile": "9876543210",
                "password": "password123",
                "age": "30",
                "gender": "Male",
                "state": "Telangana",
                "district": "Hyderabad",
            },
        )
        self.assertEqual(dup.status_code, 400)

        self.client.post("/logout")
        bad_login = self.client.post("/login", json={"identifier": "9876543210", "password": "wrong"})
        self.assertEqual(bad_login.status_code, 401)

        good_login = self.client.post("/login", json={"identifier": "9876543210", "password": "password123"})
        self.assertEqual(good_login.status_code, 200)
        self.assertEqual(good_login.get_json()["user"]["district"], "Visakhapatnam")

    def test_emergency_chest_pain(self):
        result = analyze_symptoms("I am having severe chest pain and tightness")
        self.assertEqual(result["severity"], "EMERGENCY")
        self.assertTrue(result["is_emergency"])
        self.assertIn("Cardiac / Chest Pain", result["matched_categories"])
        self.assertEqual(result["primary_specialty"]["id"], "cardiology")
        self.assertTrue(len(result["precautions"]) > 0)
        self.assertTrue(len(result["solutions"]) > 0)

    def test_small_problems_never_trigger_emergency(self):
        for msg in [
            "I have mild cough and cold",
            "I have a small cut on my finger",
            "blood is coming from my gums when brushing",
            "I have a small heart problem checkup question",
            "I twisted my ankle and cannot walk properly",
            "I have mild fever, no chest pain, no difficulty breathing",
        ]:
            res = analyze_symptoms(msg)
            self.assertFalse(res["is_emergency"], f"False emergency for: {msg}")
            self.assertNotEqual(res["severity"], "EMERGENCY", f"False EMERGENCY severity for: {msg}")

    def test_kidney_gynecology_dental_dermatology_neuro(self):
        self.assertEqual(
            analyze_symptoms("I have severe flank pain, fever, and blood in urine")["primary_specialty"]["id"],
            "nephrology",
        )
        self.assertEqual(
            analyze_symptoms("I am pregnant and having heavy bleeding and cramps")["severity"],
            "EMERGENCY",
        )
        self.assertEqual(
            analyze_symptoms("I have severe toothache and swollen gums")["primary_specialty"]["id"],
            "dentistry",
        )
        self.assertEqual(
            analyze_symptoms("I have circular itchy ringworm rash on my skin")["primary_specialty"]["id"],
            "dermatology",
        )
        self.assertEqual(
            analyze_symptoms("Sudden face drooping and slurred speech")["primary_specialty"]["id"],
            "neurology",
        )

    def test_safe_spelling_correction_preserves_valid_words(self):
        hear_res = analyze_symptoms("I cannot hear properly from my left ear")
        self.assertNotIn("Cardiac / Chest Pain", hear_res["matched_categories"])
        self.assertEqual(hear_res["spelling_corrections"], [])

        typo_res = analyze_symptoms("I have kidny pain and burning urination")
        self.assertEqual(typo_res["primary_specialty"]["id"], "nephrology")
        self.assertTrue(any("kidney" in c for c in typo_res["spelling_corrections"]))

    def test_helplines_and_specialties_endpoints(self):
        h_res = self.client.get("/helplines")
        self.assertEqual(h_res.status_code, 200)
        nums = {h["number"] for h in h_res.get_json()["helplines"]}
        self.assertIn("108", nums)
        self.assertIn("112", nums)
        self.assertIn("102", nums)

        s_res = self.client.get("/specialties")
        self.assertEqual(s_res.status_code, 200)
        ids = {s["id"] for s in s_res.get_json()["specialties"]}
        for expected in ("cardiology", "nephrology", "gynecology", "dermatology", "dentistry"):
            self.assertIn(expected, ids)

    @patch("app.send_emergency_alert")
    def test_small_and_urgent_problems_do_not_send_email_even_with_history(self, mock_alert):
        self._register_and_login("9876543211")
        # User registered with known_conditions="Heart problem, Asthma", asking about mild cold
        res = self.client.post("/chat", json={"message": "I have mild cold and runny nose"})
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["severity"], "LOW")
        self.assertIsNone(data["alert_info"])
        mock_alert.assert_not_called()

        # Urgent non-emergency should also NOT send email automatically
        urgent_res = self.client.post("/chat", json={"message": "I have sharp kidney stone pain and burning urination"})
        self.assertEqual(urgent_res.status_code, 200)
        urgent_data = urgent_res.get_json()
        self.assertEqual(urgent_data["severity"], "URGENT")
        self.assertTrue(len(urgent_data["emergency_helplines"]) > 0)
        mock_alert.assert_not_called()

    @patch("app.send_emergency_alert")
    def test_severe_emergency_sends_registered_patient_details_in_email(self, mock_alert):
        self._register_and_login("9876543212")
        mock_alert.return_value = {"alert_sent": True, "status": "Mocked severe email sent"}
        res = self.client.post("/chat", json={"message": "I have severe chest pain and difficulty breathing"})
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["severity"], "EMERGENCY")
        self.assertTrue(len(data["emergency_helplines"]) > 0)
        mock_alert.assert_called_once()
        profile = mock_alert.call_args.kwargs["patient_profile"]
        self.assertEqual(profile["full_name"], "Ravi Kumar")
        self.assertEqual(profile["mobile"], "9876543212")
        self.assertEqual(profile["state"], "Andhra Pradesh")
        self.assertEqual(profile["district"], "Visakhapatnam")

    @patch("alert_service.smtplib.SMTP")
    def test_alert_service_rejects_non_severe_and_escapes_severe_html(self, mock_smtp):
        non_severe = send_emergency_alert("mild cold", ["Mild Fever"], "sess1234", severity="LOW")
        self.assertFalse(non_severe["alert_sent"])
        mock_smtp.assert_not_called()

        with patch.dict(
            "os.environ",
            {
                "SMTP_SERVER": "smtp.gmail.com",
                "SMTP_PORT": "587",
                "SMTP_EMAIL": "doctor@example.com",
                "SMTP_PASSWORD": "secret",
                "STAFF_ALERT_EMAIL": "hospital@example.com",
            },
        ):
            smtp_instance = MagicMock()
            mock_smtp.return_value.__enter__.return_value = smtp_instance
            res = send_emergency_alert(
                patient_message="<script>alert(1)</script> crushing chest pain",
                categories=["Cardiac / Chest Pain"],
                session_id="12345678-abcd",
                severity="EMERGENCY",
                specialty_name="Cardiology (Heart)",
                precautions=["Sit upright immediately"],
                patient_profile={
                    "full_name": "Ananya",
                    "mobile": "9876501234",
                    "gender": "Female",
                    "age": "29",
                    "state": "Andhra Pradesh",
                    "district": "Guntur",
                },
            )
            self.assertTrue(res["alert_sent"])
            sent_msg = smtp_instance.send_message.call_args[0][0]
            self.assertIn("SEVERE EMERGENCY", sent_msg["Subject"])
            self.assertIn("9876501234", sent_msg["Subject"])
            html_part = sent_msg.get_payload()[1].get_payload(decode=True).decode("utf-8")
            self.assertNotIn("<script>", html_part)
            self.assertIn("&lt;script&gt;", html_part)
            self.assertIn("tel:9876501234", html_part)
            self.assertIn("Guntur, Andhra Pradesh", html_part)


if __name__ == "__main__":
    unittest.main()
