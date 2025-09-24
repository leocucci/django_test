from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Question, Choice, HXTIntro
from django.http import Http404

def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    context = {"latest_question_list": latest_question_list}
    return render(request, "polls/index.html", context)

def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/detail.html", {"question": question})

def results(request, question_id):
    response = "您正在查看问题 %s 的结果."
    return HttpResponse(response % question_id)

def vote(request, question_id):
    return HttpResponse("您正在为题目 %s 投票." % question_id)

def show_intro(request):
    return HttpResponse("Mark: HXT")