from django.urls import path
from .views import authviews as av
from .views import studentviews as sv
from rest_framework_simplejwt.views import(TokenRefreshView,TokenObtainPairView)
urlpatterns=[
    path('student/api/token/',TokenObtainPairView.as_view()),
    path('student/api/token/refresh/',TokenRefreshView.as_view()),
    path('student/welcome/',sv.welcome),
    path('student/',sv.StudentApi.as_view()),
    path('student/register/',av.registerview.as_view()),
    path('student/logout/',av.logoutview.as_view()),
]