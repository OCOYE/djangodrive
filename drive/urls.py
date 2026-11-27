from rest_framework import routers
from drive.views import FolderViewSet, FilesViewSet

router = routers.DefaultRouter()
router.register(r"folder", FolderViewSet)
router.register(r"files", FilesViewSet)
urlpatterns = router.urls
