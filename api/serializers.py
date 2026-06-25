from rest_framework import serializers
from .models import Student,Product

# Hum ModelSerializer use kar rahe hain jo code bohat short kar deta hai
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__' 

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


