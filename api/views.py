from rest_framework import viewsets # viewsets import karna hai
from .models import Student,Product
from .serializers import StudentSerializer, ProductSerializer
# from rest_framework.authentication import TokenAuthentication # 👈 Token check karne wali machine
from rest_framework.permissions import IsAuthenticated # 👈 Taala (Sirf login bando ke liye)
# Sirf ek ModelViewSet saara kaam (GET, POST, PUT, DELETE) akele kar dega!
# Ye 2 nayi libraries import karein 👇
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter




# This is a test comment for my new branch

from rest_framework_simplejwt.authentication import JWTAuthentication 

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    authentication_classes = [JWTAuthentication]  # API ko bataya ke Token wali chabi check karni hai
    permission_classes = [IsAuthenticated] # Taala laga diya! Sirf login banda hi aa sakta hai



    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ['city'] 

    search_fields = ['name'] 

    ordering_fields = ['id'] 



class productviewset(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer