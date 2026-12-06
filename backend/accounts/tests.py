from urllib.parse import parse_qs, urlparse
import re
from django.core import mail
from django.test import TestCase, override_settings
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from ai.ai_engine import parse_booking_query, analyze_sentiment

User = get_user_model()

class AccountsAndAITests(TestCase):
    def test_create_user(self):
        user = User.objects.create_user(
            email='customer@test.com',
            name='John Test',
            password='testpassword123',
            role='customer'
        )
        self.assertEqual(user.email, 'customer@test.com')
        self.assertEqual(user.role, 'customer')
        self.assertTrue(user.check_password('testpassword123'))

    def test_nlp_booking_parser(self):
        query = "Book a table for four tomorrow at 8 PM near Madhapur"
        parsed = parse_booking_query(query)
        self.assertEqual(parsed['guests_count'], 4)
        self.assertEqual(parsed['time_slot'], '20:00')
        self.assertEqual(parsed['location'], 'Madhapur')

    def test_sentiment_scorer(self):
        food_comment = "The pizza was absolutely delicious!"
        food_sentiment = analyze_sentiment(food_comment, 3)
        self.assertGreater(food_sentiment['food_score'], 3.0)

        service_comment = "The service was extremely slow."
        service_sentiment = analyze_sentiment(service_comment, 3)
        self.assertLess(service_sentiment['service_score'], 3.0)

    @override_settings(
        EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',
        FRONTEND_URL='https://dining-in-app.netlify.app',
    )
    def test_forgot_and_reset_password_flow(self):
        user = User.objects.create_user(
            email='reset@test.com',
            name='Reset User',
            password='oldpassword123',
            role='customer',
        )
        client = APIClient()

        # Unknown email returns generic 200 without sending mail
        resp = client.post('/api/accounts/forgot-password/', {'email': 'nobody@test.com'}, format='json')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(mail.outbox), 0)

        # Existing email sends reset link pointing to FRONTEND_URL
        resp = client.post('/api/accounts/forgot-password/', {'email': 'reset@test.com'}, format='json')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(mail.outbox), 1)
        match = re.search(r'https://dining-in-app\.netlify\.app/reset-password\?\S+', mail.outbox[0].body)
        self.assertIsNotNone(match)
        qs = parse_qs(urlparse(match.group(0)).query)
        uid, token = qs['uid'][0], qs['token'][0]

        # Reset password with valid uid & token
        resp = client.post(
            '/api/accounts/reset-password/',
            {'uid': uid, 'token': token, 'new_password': 'newpassword456'},
            format='json',
        )
        self.assertEqual(resp.status_code, 200)
        user.refresh_from_db()
        self.assertTrue(user.check_password('newpassword456'))

        # Reusing the same token fails
        resp = client.post(
            '/api/accounts/reset-password/',
            {'uid': uid, 'token': token, 'new_password': 'anotherpassword'},
            format='json',
        )
        self.assertEqual(resp.status_code, 400)
