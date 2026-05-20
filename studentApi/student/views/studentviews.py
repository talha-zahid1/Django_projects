from django.http import HttpResponse
from rest_framework.response import Response
from rest_framework.views import APIView
from ..serializers import student_serializer
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from ..models import students

def welcome(req):
    return HttpResponse("<h1>Welcome To The Student API <h1>")
class StudentApi(APIView):
    authentication_classes=[JWTAuthentication]
    permission_classes=[IsAuthenticated]
    
    def post(self, req):
        if not req.user.groups.filter(name='admin').exists():
            return Response({'error':'forbidden'},status=403)
        serializer=student_serializer(data=req.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    
    
    
    def get(self, req):
        if not req.user.has_perm('student.view_students'):
            return Response({'error': 'Forbidden'}, status=403)
        if "id" in req.GET:
            record = self.get_single(int(req.GET.get("id")))
            if record is None:
                return Response({"error": "Not Found"}, status=404)
            serializer=student_serializer(record)
            return Response(serializer.data)
        else:
            record = self.get_all()
            print(record)
            serializer=student_serializer(record,many=True)
            print(serializer.data)
            return Response(serializer.data)

    
    def put(self, req):
        if not req.user.groups.filter(name='admin').exists():
            return Response({'error':'forbidden'},status=403)
        data = req.data
        try:
            s = students.objects.get(roll_no=data.get("roll_no"))
        except students.DoesNotExist:
            return Response({"error": "Not Found"}, status=404)
        serializer=student_serializer(s,data=req.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
        
    
    def patch(self,req):
        if not req.user.groups.filter(name='admin').exists():
            return Response({'error':'Forbidden'},status=403)
        id=int(req.GET.get('id'))
        try:
            s=students.objects.get(roll_no=id)
        except students.DoesNotExist:
            return Response({"error": "Not Found"}, status=404)
        serializer=student_serializer(s,data=req.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'id':id,'message':'Updated'})
        return Response(serializer.errors)
    
    def delete(self, req):
        if not req.user.groups.filter(name='admin').exists():
            return Response({'error':'Forbidden'},status=403)
        id = req.GET.get("id")
        try:
            s = students.objects.get(roll_no=int(id))
            s.delete()
            return Response({"message": f"student with id {id} has been deleted"})
        except students.DoesNotExist:
            return Response({"error": "Not Found"}, status=404)
        
    def get_single(self, id: int):
        try:
            return students.objects.get(roll_no=id)
        except students.DoesNotExist:
            return None
      
    def get_all(self):
        return students.objects.all()
