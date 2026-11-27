from django.test import TestCase


class EventsSmokeTests(TestCase):
    def test_dashboard_loads(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
