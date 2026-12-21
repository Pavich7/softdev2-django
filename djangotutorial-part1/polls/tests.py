from django.test import TestCase


class IndexTests(TestCase):
    def test_index(self):
        self.assertContains(self.client.get("/polls/"), "Hello, world.")
