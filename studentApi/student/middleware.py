from django.http.response import JsonResponse
class Mymiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self,req):
        public_routes = [
            '/studentApi/student/welcome/',
            '/studentApi/student/api/token/',
            '/studentApi/student/api/token/refresh/',
            '/studentApi/student/register/',
            '/studentApi/student/',
        ]
        if req.path in public_routes:
            return self.get_response(req)
        # get_response is method provided by django it returns the req object after middleware finishes 

        if req.user.is_authenticated:
            return self.get_response(req)
            
        return JsonResponse({"message":"The User is Not logged in"},status=401)