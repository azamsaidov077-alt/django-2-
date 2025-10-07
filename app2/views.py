from django.shortcuts import render
from django.http import HttpResponse

def juft_toq(request):
    son= 13
    if son%2==0:
        return HttpResponse(f"{son}-juft son")
    else:
        return HttpResponse(f"{son}-toq son")
def katta_son(request):
    a=42
    b=50
    katta=max(a,b)
    return HttpResponse(f"{a} va {b} dan kattasi {katta}")
def bolish(request):
    a=100
    b=5
    return HttpResponse(f"{a} v {b}={a/b}")
