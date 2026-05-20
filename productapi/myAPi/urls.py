from django.urls import path
from .views import authviews as av
from .views import productviews as pv
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView


urlpatterns=[
    path('productapi/api/token/',TokenObtainPairView.as_view()),
    path('productapi/api/token/refresh/',TokenRefreshView.as_view()),
    path('productapi/register/',av.register_view.as_view()),
    path('productapi/<int:id>/',pv.product_api.as_view()),
    path('productapi/', pv.product_api.as_view()),
    path('productapi/welcome/',pv.welcome),
]