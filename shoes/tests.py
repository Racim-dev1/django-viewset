from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class LoginViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username='tester',
            password='test-password',
        )

    def test_login_page_renders(self):
        response = self.client.get(reverse('login'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'csrfmiddlewaretoken')
        self.assertContains(response, 'name="username"')
        self.assertContains(response, '/static/shoes/css/login.css')

    def test_valid_credentials_log_in(self):
        response = self.client.post(reverse('login'), {
            'username': 'tester',
            'password': 'test-password',
        })

        self.assertContains(response, 'Logged in')
        self.assertContains(response, '/static/shoes/css/login.css')
        self.assertContains(response, 'login-success')
        self.assertEqual(int(self.client.session['_auth_user_id']), self.user.id)

    def test_invalid_credentials_are_rejected(self):
        response = self.client.post(reverse('login'), {
            'username': 'tester',
            'password': 'wrong-password',
        })

        self.assertContains(response, 'Invalid credentials')


class SignupViewTests(TestCase):
    def test_signup_page_renders(self):
        response = self.client.get(reverse('signup'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'csrfmiddlewaretoken')
        self.assertContains(response, 'name="password_confirm"')
        self.assertContains(response, '/static/shoes/css/signup.css')

    def test_valid_signup_creates_and_logs_in_user(self):
        response = self.client.post(reverse('signup'), {
            'username': 'new-user',
            'email': 'new-user@example.com',
            'password': 'StrongPass123!',
            'password_confirm': 'StrongPass123!',
        })

        self.assertContains(response, 'Account created')
        self.assertTrue(get_user_model().objects.filter(username='new-user').exists())
        self.assertEqual(int(self.client.session['_auth_user_id']), get_user_model().objects.get(username='new-user').id)

    def test_password_mismatch_is_rejected(self):
        response = self.client.post(reverse('signup'), {
            'username': 'new-user',
            'email': 'new-user@example.com',
            'password': 'StrongPass123!',
            'password_confirm': 'DifferentPass123!',
        })

        self.assertContains(response, 'Passwords do not match.')
        self.assertFalse(get_user_model().objects.filter(username='new-user').exists())
