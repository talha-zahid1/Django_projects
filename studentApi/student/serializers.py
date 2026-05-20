from .models import students
from rest_framework import serializers
from django.contrib.auth.models import User
class student_serializer(serializers.ModelSerializer):
    roll_no = serializers.IntegerField(read_only=True)
    class Meta:
        model=students
        fields='__all__'
class register_serializer(serializers.Serializer):
    username=serializers.CharField()
    email=serializers.EmailField()
    password=serializers.CharField(write_only=True)
        