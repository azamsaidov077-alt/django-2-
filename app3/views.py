from django.shortcuts import render
from django.http import HttpResponse
def teskari_soz(request):
    soz="django"
    teskari=soz[::-1]
    return HttpResponse(f"{soz} teskari yozuvi - {teskari} ")
def baho(request):
    ball=83
    if ball>=90:
        natija="a-alo"
    elif ball>=80:
        natija="b-yaxshi"
    elif ball>=70:
        natija="c-orta"

    return HttpResponse(f"sizning bahoyingiz: {natija}")
def sana(request):
    from datetime import date
    bugun=date.today()
    return HttpResponse(f"bugungi sana {bugun}")