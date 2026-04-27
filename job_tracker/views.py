from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib import messages


from .models import Job



def job_list(request):
    jobs = Job.objects.all().order_by("-created_at")
    return render(request, "job_tracker/dashboard.html", {"jobs": jobs})



def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, "job_tracker/detail.html", {"job": job})

@login_required
def job_create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")

        Job.objects.create(
            title=title,
            description=description,
            created_by=request.user
        )
        return redirect("job_list")

    return render(request, "job_tracker/form.html")



@login_required
def job_edit(request, pk):
    job = get_object_or_404(Job, pk=pk)

    if job.created_by != request.user:
        return HttpResponseForbidden()

    if request.method == "POST":
        job.title = request.POST.get("title")
        job.description = request.POST.get("description")
        job.save()
        return redirect("job_detail", pk=job.pk)

    return render(request, "job_tracker/form.html", {"job": job})


@login_required
def job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk)

    if job.created_by != request.user:
        return HttpResponseForbidden()

    if request.method == "POST":
        job.delete()
        return redirect("job_list")

    return render(request, "job_tracker/job_confirm_delete.html", {"job": job})



@login_required
def dashboard(request):
    jobs = Job.objects.filter(created_by=request.user)
    return render(request, "job_tracker/dashboard.html", {"jobs": jobs})

def register(request):
    if request.user.is_authenticated:
        return redirect("job_list")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Акаунт створено!")
            return redirect("job_list")
    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})

def home(request):
    return render(request, "job_tracker/home.html")