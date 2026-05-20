from django.contrib.auth.models import User
from django.contrib.auth import logout

from rest_framework.views import APIView
from django.contrib.auth.models import Group
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from ..serializers import register_serializer
from rest_framework.response import Response

class registerview(APIView):
    def get_tokens(self,user):
        refresh=RefreshToken.for_user(user=user)
        return{
            'refresh':str(refresh),
            'access':str(refresh.access_token),
        }
    def post(self,req):
        permission=[AllowAny]
        serializer=register_serializer(data=req.data)
        if serializer.is_valid():
            data=serializer.validated_data
            print(serializer.validated_data)
            user=User.objects.create_user(data['username'],data['email'],data['password'])
            student_grp=Group.objects.get(name='studentsview')
            user.groups.add(student_grp)
            tokens=self.get_tokens(user=user)
            result={"user_name":user.username,"email":user.email}
            return Response({"tokens":tokens,"user":result})
        return Response(serializer.errors)
    
class logoutview(APIView):
    
    def get(self,req):
        permission=[IsAuthenticated]
        logout(req)
        return Response({"message":"The User Has Logged out"})
        