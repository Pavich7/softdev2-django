from django.urls import path

from . import views

app_name = "quiz"

urlpatterns = [
    # ex: /quiz/
    path("", views.index, name="myu_index"),
    # ex: /quiz/5/
    path("<int:question_id>", views.detail, name="myu_detail"),
    # ex: /quiz/5/results/
    path("<int:question_id>/results/", views.results, name="myu_results"),
    # ex: /quiz/5/vote/
    path("<int:question_id>/vote/", views.vote, name="myu_vote"),
]