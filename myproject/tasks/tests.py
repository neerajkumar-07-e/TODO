from django.contrib.auth import get_user_model
from django.test import TestCase


class LoginPageTests(TestCase):
    def test_homepage_displays_login_form(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password"')

    def test_valid_login_redirects_to_admin(self):
        user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password-123',
        )

        response = self.client.post(
            '/',
            {'username': user.username, 'password': 'test-password-123'},
        )

        self.assertRedirects(response, '/admin/', fetch_redirect_response=False)
