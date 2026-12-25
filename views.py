from django.shortcuts import render
from django.db.models import Count
from .forms import PetitionForm
from .models import Petition
def home(request): return render(request,"petitions/home.html")
def submit_petition(request):
    if request.method=="POST":
        form=PetitionForm(request.POST)
        if form.is_valid():
            p=form.save()
            return render(request,"petitions/submitted.html",{"petition":p})
    else: form=PetitionForm()
    return render(request,"petitions/submit.html",{"form":form})
def track_petition(request):
    p=None; searched=False
    if request.method=="POST":
        searched=True
        p=Petition.objects.filter(petition_id=request.POST.get("petition_id","").strip().upper()).first()
    return render(request,"petitions/track.html",{"petition":p,"searched":searched})
def dashboard(request):
    qs=Petition.objects.order_by("-created_at")
    counts={x["status"]:x["total"] for x in qs.values("status").annotate(total=Count("id"))}
    return render(request,"petitions/dashboard.html",{"petitions":qs,"counts":counts,"total":qs.count()})
