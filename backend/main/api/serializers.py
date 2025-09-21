from django.contrib.auth import get_user_model;
from django.contrib.auth.password_validation import validate_password;
from rest_framework import serializers;
from rest_framework.validators import UniqueValidator;
from .models import *;
from .tools.validation import validators;
import re;


User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id', 
            'username', 
            'email', 
            'first_name', 
            'last_name'
        ]
        extra_kwargs = {
            'first_name': {'required': False},
            'last_name': {'required': False}
        }


class RegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(
            required=True,
            validators=[UniqueValidator(queryset=User.objects.all())]
            )
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = [
            'username', 
            'password', 
            'password2', 
            'email', 
            'first_name', 
            'last_name'
        ]

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price must be non-negative.")
        return value

    def validate_isbn(self, value):
        if not value.replace('-', '').isdigit():
            raise serializers.ValidationError("ISBN must contain only numbers or dashes.")
        return value


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = '__all__'

    def validate_street(self, value):
        if not value:
            raise serializers.ValidationError("Street cannot be empty.")
        return value

    def validate_city(self, value):
        if not value:
            raise serializers.ValidationError("City cannot be empty.")
        return value

    def validate_country(self, value):
        if not value:
            raise serializers.ValidationError("Country cannot be empty.")
        return value
        
    def validate_postal_code(self, value):
        if not value:
            raise serializers.ValidationError("Postal Code cannot be empty.")
        country = self.initial_data.get("country")
        return validators.validate_postal_code(value, country)


class CustomerSerializer(serializers.ModelSerializer):
    addresses = AddressSerializer()
    
    class Meta:
        model = Customer
        fields = '__all__'

    def validate_f_name(self, value):
        if not re.match(r"^[A-Za-z'-]{2,50}$", value):
            raise serializers.ValidationError("First name contains invalid characters")
        return value

    def validate_l_name(self, value):
        if not re.match(r"^[A-Za-z'-]{2,50}$", value):
            raise serializers.ValidationError("Last name contains invalid characters")
        return value
        
    def validate_email(self, value):
        if Customer.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists.")
        return value

    def create(self, validated_data):
        address_data = validated_data.pop('addresses', None)
        with transaction.atomic():
            customer = Customer.objects.create_customer(**validated_data)
            if address_data:
                Address.objects.get_or_create(
                    customer=customer,
                    street=address_data['street'],
                    city=address_data['city'],
                    postal_code=address_data['postal_code'],
                    country=address_data['country'],
                    defaults={'is_default': address_data.get('is_default', False)}
                )
        return customer    