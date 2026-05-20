from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from ..models import product_data
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.http.response import HttpResponse
from ..serializer import product_serializer

def welcome(req):
    return HttpResponse("<h1>Welcome to ProductApi</h1>")


class product_api(APIView):
    permission_classes=[IsAuthenticated]
    authentication_classes=[JWTAuthentication]


    def get(self,req,id=None):    
        if id:
            query_set=self.get_one(id=id)
            if query_set:
                serializer=product_serializer(query_set)
                return Response(serializer.data)
            
            return Response({'message':'Product Not Found'},status=404)
        else:
            query_set=self.get_all()
            serializer=product_serializer(query_set,many=True)
            return Response(serializer.data)
    def post(self,req,id=None):
        if not req.user.groups.filter(name='admin').exists():
            return Response({'message':'Forbidden'},status=403)
        
        serializer=product_serializer(data=req.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data)
        
    
    def put(self,req,id):
        if not req.user.groups.filter(name='admin').exists():
            return Response({'message':'Forbidden'},status=403)
        
        try:
            p=product_data.objects.get(id=int(id))
        except product_data.DoesNotExist:
            return Response({'message':'Not Found'},status=404)
        serializer=product_serializer(p,data=req.data,partial=False)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data)
        
    
    def patch(self,req,id):
        if not req.user.groups.filter(name='admin').exists():
            return Response({'message':'Forbidden'},status=403)
        
        try:
            p=product_data.objects.get(id=int(id))
        except product_data.DoesNotExist:
            return Response({'message':'poduct Not Found'},status=404)
        serializer=product_serializer(p,data=req.data,partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data)
        
    def delete(self,req,id):
        if not req.user.groups.filter(name='admin').exists():
            return Response({'message':'Forbidden'},status=403)
        
        try:
            p=product_data.objects.get(id=int(id))
        except product_data.DoesNotExist:
            return Response({'message':'Not Found'},status=404)
        p.delete()
        return Response({'message':'Product Deleted','status':True})
    def get_all(self):
        return product_data.objects.all()
    def get_one(self,id):
        try:
            return product_data.objects.get(id=id)
        except product_data.DoesNotExist:
            return None