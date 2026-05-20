from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from ..serializer import user_info
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import login,logout
from rest_framework.permissions import AllowAny,IsAuthenticated


class register_view(APIView):
    permission_classes=[AllowAny]
    def get_tokens(self,user):
        refresh=RefreshToken.for_user(user=user)
        return{
            'refresh':str(refresh),
            'access':str(refresh.access_token),
        }
    def post(self,req):
        data=req.data
        serializer=user_info(data=data)
        if serializer.is_valid():
            
            user=User.objects.create_user(username=data.get('username'),email=data.get('email'),password=data.get('password'))
            tokens=self.get_tokens(user=user)
            login(req,user)
            return Response({
                'user':{
                    'username':user.username,
                    'email':user.email,
                },
                'tokens':tokens,
            })
        return Response(serializer.errors) 
class logout_view(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,req):
        logout(req)
        return Response({
            'status':True,
            'message':'LoggedOut Successfully'
        })
