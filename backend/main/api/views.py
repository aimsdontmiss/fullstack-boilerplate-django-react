from django.shortcuts import render, redirect;
from django.conf import settings;
from django.db import IntegrityError;
from django.contrib.auth.models import User
from rest_framework.decorators import api_view, permission_classes;
from rest_framework.permissions import IsAuthenticated;
from rest_framework.response import Response;
# from django.middleware.csrf import get_token;
from .serializers import *;
from .models import *;
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer;
from rest_framework_simplejwt.views import TokenObtainPairView;
from rest_framework_simplejwt.tokens import AccessToken
from .utils import store_jwt;
import uuid;



# Create your views here.

# ALL URL ENDPOINTS
@api_view(['GET'])
def apiOverview(request):
    api_urls = {
        # USER ENDPOINTS
        'User List': 'v1/user-list/',   
        'User Register': 'v1/user-register/',
        
        # TOKEN AUTH. ENDPOINTS
        'Token Obtain Pair': 'v1/token/',
        'Token Refresh': 'v1/token/refresh/',
        'Token Verify': 'v1/token/verify/',

        # GET CSRF TOKEN
        'Get CSRF Token': 'v1/get-token-yt/',

    }
    return Response(api_urls)


# TOKEN AUTH. VIEWS
class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom claims
        token['username'] = user.username
        # token['jti'] = str(uuid.uuid4())
        # ...

        return token
    

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

    def post(self, request, *args, **kwargs):
        # Let SimpleJWT handle authentication
        response = super().post(request, *args, **kwargs)

        # Grab the access token from the response
        access_token = response.data.get('access')
        if access_token:
            token = AccessToken(access_token)
            store_jwt(
                user_id=token['user_id'],
                jti=token['jti'],
                exp=token['exp']
            )
        return response

'''
                !-----------> USER VIEWS <-----------!
'''


@api_view(['GET'])
def userList(request):
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def userRegister(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid(raise_exception=True):
        serializer.create(serializer.validated_data)
    
    return Response(serializer.data) 


'''
                !-----------> CSRF VIEW <-----------!
'''

# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def get_csrf_token(request):
#     csrf_token = get_token(request)
#     return Response({'csrfToken': csrf_token})

