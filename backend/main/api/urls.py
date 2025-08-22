from django.urls import path, include;
from django.conf import settings;
from django.conf.urls.static import static;
from .views import *;
from rest_framework_simplejwt.views import ( 
    TokenRefreshView, TokenVerifyView 
    );


urlpatterns = [

    path('', apiOverview, name='api-overview'),

    path('v1/token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('v1/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('v1/token/verify/', TokenVerifyView.as_view(), name='token_verify'),

    path('v1/user-list/', userList, name='user-list'),
    path('v1/user-register/', userRegister, name='user-register'),

    # path('v1/get-token-yt/', get_csrf_token, name='get-token-yt'),


]




if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)