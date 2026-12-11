from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Job
from .forms import JobForm
from django.contrib import messages


def job_list(request):

    jobs = Job.objects.all().order_by('-created_at')

    search = request.GET.get('search')

    if search:

        jobs = jobs.filter(
            Q(title__icontains=search) |
            Q(company__icontains=search) |
            Q(location__icontains=search)
        )

    return render(
        request,
        'jobs/job_list.html',
        {'jobs': jobs}
    )


@login_required
def create_job(request):

    if request.user.role != 'recruiter':
        return redirect('job_list')

    if request.method == 'POST':

        form = JobForm(request.POST)

        if form.is_valid():

            job = form.save(commit=False)

            job.recruiter = request.user

            job.save()
            messages.success(request, 'Job posted successfully!')
            return redirect('job_list')

    else:

        form = JobForm()

    return render(
        request,
        'jobs/create_job.html',
        {'form': form}
    )


def job_detail(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    return render(
        request,
        'jobs/job_detail.html',
        {'job': job}
    )


@login_required
def my_jobs(request):

    jobs = Job.objects.filter(
        recruiter=request.user
    )

    return render(
        request,
        'jobs/my_jobs.html',
        {'jobs': jobs}
    )


@login_required
def delete_job(request, job_id):

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    if request.method == 'POST':

        job.delete()
        messages.success(request, 'Job deleted successfully!')
        return redirect('my_jobs')

    return render(
        request,
        'jobs/delete_job.html',
        {'job': job}
    )
