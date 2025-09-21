from django.shortcuts import render, redirect;
from django.conf import settings;
from django.db import IntegrityError;
from django.contrib.auth.models import User
from rest_framework.decorators import api_view, permission_classes;
from rest_framework.permissions import IsAdminUser, IsAuthenticated, AllowAny;
from rest_framework.response import Response;
from rest_framework.exceptions import APIException;
from rest_framework import status;
from .serializers import *;
from .models import *;
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer;
from rest_framework_simplejwt.views import TokenObtainPairView;
from rest_framework_simplejwt.tokens import AccessToken
from .utils import store_jwt;
import uuid;
import logging;
from django.shortcuts import get_object_or_404;




logger = logging.getLogger(__name__)

# Create your views here.

# ALL URL ENDPOINTS
@api_view(['GET'])
@permission_classes([AllowAny])
def api_overview(request):
    api_urls = {
        # USER ENDPOINTS
        'User List': 'v1/user-list/',   
        'User Register': 'v1/user-register/',

        # BOOK ENPOINTS
        'Book List': 'v1/book-list/',
        'Book Create': 'v1/book-create/',
        
        # TOKEN AUTH. ENDPOINTS
        'Token Obtain Pair': 'v1/token/',
        'Token Refresh': 'v1/token/refresh/',
        'Token Verify': 'v1/token/verify/',

        # GET CSRF TOKEN
        # 'Get CSRF Token': 'v1/get-token-yt/',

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
def user_list(request):
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def user_register(request):
    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid(raise_exception=True):
        serializer.create(serializer.validated_data)
    
    return Response(serializer.data) 


'''
                !-----------> BOOK VIEW <-----------!
'''
@api_view(['GET'])
@permission_classes([AllowAny])
def book_list(request):
    try:
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    # PROPER EXCEPTION HANDLING TECHNIQUE
    except APIException as e:
        return Response({"detail": str(e)}, status=e.status_code)
    
    except Exception:
        logger.exception("Unexpected error fetching books")
        return Response(
            {"detail": "Unable to fetch book list at this time."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['POST'])
@permission_classes([IsAdminUser])
def book_create(request):
    try:
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    except APIException as e:
        return Response({"detail": str(e)}, status=e.status_code)
    
    except Exception:
        logger.exception("Unexpected error creating a book")
        return Response(
            {"detail": "Unable to create book at this time."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['GET'])
@permission_classes([AllowAny])
def book_detail(request, slug):
    try:
        book = get_object_or_404(Book, slug=slug)
        serializer = BookSerializer(book)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    # PROPER EXCEPTION HANDLING TECHNIQUE
    except APIException as e:
        return Response({"detail": str(e)}, status=e.status_code)
    
    except Exception:
        logger.exception("Unexpected error fetching book")
        return Response(
            {"detail": "Unable to fetch book at this time."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )



'''
                !-----------> CSRF VIEW <-----------!
'''

# @api_view(['GET'])
# @permission_classes([IsAuthenticated])
# def get_csrf_token(request):
#     csrf_token = get_token(request)
#     return Response({'csrfToken': csrf_token})

