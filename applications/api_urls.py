from rest_framework.routers import DefaultRouter
from .api_views import ApplicationViewSet

router = DefaultRouter()

router.register(
    'applications',
    ApplicationViewSet,
    basename='applications'
)

urlpatterns = router.urls