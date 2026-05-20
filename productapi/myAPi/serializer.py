from rest_framework import serializers
from .models import product_data

class product_serializer(serializers.ModelSerializer):
    class Meta:
        model=product_data
        exclude = ['id']
class user_info(serializers.Serializer):
    username=serializers.CharField()
    email=serializers.EmailField()
    password=serializers.CharField(write_only=True)

