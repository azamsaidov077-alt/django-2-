from django.shortcuts import render
from django.http import HttpResponse

def min_son(request):
    a=10,7
    return HttpResponse(f"10 va 7 qaysi kichik?{min(a)}")
def familya_qaytar(request):
    f="saidov"
    return HttpResponse(f" azam {f}")
def parol(request):
    p=1111
    if p==1111:
        return HttpResponse("parol togri")
    else:
        return HttpResponse("parol xato")
