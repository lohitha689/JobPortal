
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages

from .forms import RegisterForm


def register(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                'Registration successful! Welcome to Job Portal.'
            )

            return redirect('job_list')

        else:

            messages.error(
                request,
                'Please correct the errors in the form.'
            )

    else:

        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def logout_user(request):

    logout(request)

    messages.success(
        request,
        'You have logged out successfully.'
    )

    return redirect('job_list')
