from django.http import HttpResponse
from django.shortcuts import render

from .models import Question


def index(request):
    questions = Question.objects.order_by("-pub_date", "-pk")[:5]
    return HttpResponse(", ".join(q.question_text for q in questions), content_type="text/plain")


def detail(request, question_id):
    return HttpResponse(f"Question {question_id}")


def results(request, question_id):
    return HttpResponse(f"Results for question {question_id}")


def vote(request, question_id):
    return HttpResponse(f"Voting on question {question_id}")
