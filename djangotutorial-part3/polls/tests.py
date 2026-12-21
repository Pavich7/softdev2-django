from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Question


class PollTests(TestCase):
    def make_question(self, text="What's up?", age=0):
        return Question.objects.create(
            question_text=text, pub_date=timezone.now() - timedelta(days=age)
        )

    def test_empty_index(self):
        self.assertContains(self.client.get("/polls/"), "No polls are available.")

    def test_five_latest(self):
        rows = [self.make_question(str(i), i) for i in reversed(range(6))]
        response = self.client.get(reverse("polls:index"))
        self.assertEqual(list(response.context["latest_question_list"]), rows[:0:-1])
        self.assertContains(response, f'href="/polls/{rows[-1].pk}/"')

    def test_model_api(self):
        q = self.make_question()
        self.assertTrue(q.was_published_recently())
        self.assertFalse(self.make_question("Old", 2).was_published_recently())
        self.assertEqual(str(q), "What's up?")
        choice = q.choice_set.create(choice_text="The sky")
        self.assertEqual(str(choice), "The sky")
        self.assertEqual(choice.votes, 0)

    def test_detail_only_shows_related_choices(self):
        q = self.make_question()
        q.choice_set.create(choice_text="The sky")
        self.make_question("Other").choice_set.create(choice_text="Unrelated")
        page = self.client.get(reverse("polls:detail", args=[q.pk]))
        self.assertContains(page, "The sky")
        self.assertNotContains(page, "Unrelated")

    def test_missing_question(self):
        self.assertEqual(self.client.get("/polls/999/").status_code, 404)

    def test_placeholder_routes(self):
        for route in ("vote", "results"):
            self.assertContains(self.client.get(f"/polls/34/{route}/"), "34")

    def test_admin_can_manage_questions(self):
        admin = get_user_model().objects.create_superuser(username="tester")
        self.client.force_login(admin)
        self.assertEqual(self.client.get("/admin/polls/question/").status_code, 200)
