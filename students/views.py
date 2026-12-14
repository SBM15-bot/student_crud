from rest_framework import viewsets
from .models import StudentEntity
from .serializers import StudentEntitySerializer
class StudentEntityViewSet(viewsets.ModelViewSet):
    queryset = StudentEntity.objects.all()
    serializer_class = StudentEntitySerializer 
    