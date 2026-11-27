
from rest_framework import viewsets
from drive.models import Folder, Files
from drive.serializers import FolderSerializer, FilesSerializer

# Create your views here.
class FolderViewSet(viewsets.ModelViewSet):

    queryset = Folder.objects.all()
    serializer_class = FolderSerializer

class FilesViewSet(viewsets.ModelViewSet):
     
    queryset = Files.objects.all()
    serializer_class = FilesSerializer
