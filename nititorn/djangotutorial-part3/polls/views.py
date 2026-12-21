from django.http import HttpResponse
from django.shortcuts import render

from .models import Question


def index(request):
    return HttpResponse("Hello, world. You're at the polls index.")


def detail(request, question_id):
    return HttpResponse(f"Question {question_id}")


def results(request, question_id):
    return HttpResponse(f"Results for question {question_id}")


def vote(request, question_id):
    return HttpResponse(f"Voting on question {question_id}")
