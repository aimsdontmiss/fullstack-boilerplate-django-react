from django.urls import path, include;
from django.conf import settings;
from django.conf.urls.static import static;
from .views import *;
from rest_framework_simplejwt.views import ( 
    TokenRefreshView, TokenVerifyView 
    );


urlpatterns = [

    path('', api_overview, name='api-overview'),

    path('v1/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('v1/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('v1/token/verify/', TokenVerifyView.as_view(), name='token_verify'),

    path('v1/user-list/', user_list, name='user-list'),
    path('v1/user-register/', user_register, name='user-register'),

    path('v1/book-list/', book_list, name='book-list'),
    path('v1/book-create/', book_create, name='book-create'),
    path('v1/book-detail/<str:slug>', book_create, name='book-detail'),

    # path('v1/get-token-yt/', get_csrf_token, name='get-token-yt'),


]




if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)