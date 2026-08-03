from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views import generic
from django.contrib.auth.views import LoginView

from .models import Choice, Question


class IndexView(generic.ListView):
    template_name = "meu_app/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Retorna as últimas 5 perguntas publicadas."""
        return Question.objects.order_by("-pub_date")[:5]


class DetailView(generic.DetailView):
    model = Question
    template_name = "meu_app/detail.html"


class ResultsView(generic.DetailView):
    model = Question
    template_name = "meu_app/results.html"


def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        return render(
            request,
            "meu_app/detail.html",
            {
                "question": question,
                "error_message": "Você não selecionou uma opção.",
            },
        )
    else:
        selected_choice.votes += 1
        selected_choice.save()
        return HttpResponseRedirect(reverse("results", args=(question.id,)))


class CustomLoginView(LoginView):
    template_name = "meu_app/login.html"

    def get_success_url(self):
        # Se quiser mandar todo mundo para as enquetes após logar (inclusive o admin):
        return "/enquetes/"
