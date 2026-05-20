from django.http.response import JsonResponse

class Mymiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    def __call__(self, req,*args, **kwds):
        public_routes=[
            '/productapi/welcome/',
            '/productapi/register/',
            '/productapi/api/token/refresh/',
            '/productapi/register/',
        ]
        if req.path in public_routes:
            return self.get_response(req)
        if req.user.is_authenticated:
            return self.get_response(req)
        return JsonResponse({'success':False,'message':'The User is not LoggedIn'})