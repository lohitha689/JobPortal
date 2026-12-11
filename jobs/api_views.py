
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Job
from .serializers import JobSerializer


class JobViewSet(viewsets.ModelViewSet):

    serializer_class = JobSerializer

    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):

        return Job.objects.all()

    def perform_create(self, serializer):

        if self.request.user.role != 'recruiter':
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied(
                "Only recruiters can post jobs."
            )

        serializer.save(recruiter=self.request.user)

    def perform_update(self, serializer):

        if self.get_object().recruiter != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied(
                "You cannot update another recruiter's job."
            )

        serializer.save()

    def perform_destroy(self, instance):

        if instance.recruiter != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied(
                "You cannot delete another recruiter's job."
            )

        instance.delete()
