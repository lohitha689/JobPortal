
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from .models import Application
from .serializers import ApplicationSerializer


class ApplicationViewSet(viewsets.ModelViewSet):

    serializer_class = ApplicationSerializer

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        user = self.request.user

        if user.role == 'recruiter':
            return Application.objects.filter(
                job__recruiter=user
            )

        return Application.objects.filter(
            applicant=user
        )

    def perform_create(self, serializer):

        user = self.request.user

        if user.role != 'jobseeker':
            raise PermissionDenied(
                "Only job seekers can apply."
            )

        job = serializer.validated_data['job']

        if Application.objects.filter(
            job=job,
            applicant=user
        ).exists():

            raise PermissionDenied(
                "You have already applied for this job."
            )

        serializer.save(applicant=user)

    def perform_update(self, serializer):

        application = self.get_object()

        if application.job.recruiter != self.request.user:
            raise PermissionDenied(
                "You cannot update this application."
            )

        serializer.save(
            applicant=application.applicant,
            job=application.job
        )

    def perform_destroy(self, instance):

        if instance.job.recruiter != self.request.user:
            raise PermissionDenied(
                "You cannot delete this application."
            )

        instance.delete()
