from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from .models import Choice, Question


class QuestionTests(TestCase):
    def test_choices(self):
        question = Question.objects.create(question_text="Lunch?", pub_date=timezone.now())
        choice = question.choice_set.create(choice_text="Rice")
        self.assertEqual(choice.votes, 0)
        self.assertEqual(str(choice), "Rice")
        self.assertTrue(question.was_published_recently())
        question.delete()
        self.assertFalse(Choice.objects.filter(pk=choice.pk).exists())

    def test_admin_questions(self):
        user = get_user_model().objects.create_superuser(username="tester")
        self.client.force_login(user)
        self.assertEqual(self.client.get("/admin/polls/question/").status_code, 200)
