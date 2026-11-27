from rest_framework import serializers
from drive.models import Folder, Files

class FolderSerializer(serializers.ModelSerializer):
   class Meta:
       model = Folder
       fields = ["id", "name", "owner", "parent"]

class FilesSerializer(serializers.ModelSerializer):
   class Meta:
       model = Files
       fields = ["id", "archive_name", "owner", "folder", "file_upload"]
