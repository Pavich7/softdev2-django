from django.db.models import F
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.template import loader

from .models import mym_Choice, mym_Question


def index(request):
    latest_question_list = mym_Question.objects.order_by("-pub_date")[:5]
    template = loader.get_template("quiz/index.html")
    context = {"latest_question_list": latest_question_list}
    return HttpResponse(template.render(context, request))


# Leave the rest of the views (detail, results, vote) unchanged

def detail(request, question_id):
    try:
        question = mym_Question.objects.get(pk=question_id)
    except mym_Question.DoesNotExist:
        raise Http404("Question does not exist")
    return render(request, "quiz/detail.html", {"question": question})

def results(request, question_id):
    question = get_object_or_404(mym_Question, pk=question_id)
    return render(request, "quiz/results.html", {"question": question})

def vote(request, question_id):
    question = get_object_or_404(mym_Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, mym_Choice.DoesNotExist):
        # Redisplay the question voting form.
        return render(
            request,
            "quiz/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        return HttpResponseRedirect(reverse("quiz:myu_results", args=(question.id,)))