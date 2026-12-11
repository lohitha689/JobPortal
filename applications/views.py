from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from jobs.models import Job
from .models import Application
from .forms import ApplicationForm


@login_required
def apply_job(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    if request.user.role != 'jobseeker':
        return redirect('job_detail', job_id=job.id)

    if Application.objects.filter(
        job=job,
        applicant=request.user
    ).exists():

        return redirect('job_detail', job_id=job.id)

    if request.method == 'POST':

        form = ApplicationForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            application = form.save(commit=False)

            application.job = job

            application.applicant = request.user

            application.save()
            messages.success(
    request,
    'Your job application has been submitted successfully!'
)
            return redirect('my_applications')

    else:

        form = ApplicationForm()

    return render(
        request,
        'applications/apply.html',
        {'form': form, 'job': job}
    )


@login_required
def my_applications(request):

    applications = Application.objects.filter(
        applicant=request.user
    )

    return render(
        request,
        'applications/my_applications.html',
        {'applications': applications}
    )


@login_required
def recruiter_applications(request):

    applications = Application.objects.filter(
        job__recruiter=request.user
    )

    return render(
        request,
        'applications/recruiter_applications.html',
        {'applications': applications}
    )


@login_required
def update_status(request, application_id):

    application = get_object_or_404(
        Application,
        id=application_id,
        job__recruiter=request.user
    )

    if request.method == 'POST':

        status = request.POST.get('status')

        if status in ['accepted', 'rejected', 'pending']:

            application.status = status

            application.save()

    return redirect('recruiter_applications')
