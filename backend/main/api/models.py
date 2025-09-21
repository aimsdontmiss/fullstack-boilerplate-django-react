from django.db import models, transaction;
from urllib.parse import quote;
from django.utils.translation import gettext_lazy as _;
import uuid;


# BOOK COVER (IMAGES) PATH
def product_image_path(instance, filename):
    instance.title = quote(instance.title)
    filename = filename
    return f'products/{instance.title}/{filename}'


# ENUM BOOK TYPES
class CopyType(models.TextChoices):
    DIGITAL = "D", "Digital"
    HARD    = "H", "Hard"
    SOFT    = "S", "Soft"


# Create your models here.
class Author(models.Model):
    f_name  = models.CharField(default='John', max_length=50, null=True)
    l_name  = models.CharField(default='Doe', max_length=50, null=True, db_index=True)
    country = models.CharField(max_length=50, null=False)

    def __str__(self):
        return f'{self.l_name}, {self.f_name}'


class Book(models.Model):
    title     = models.CharField(max_length=50, null=False)
    author    = models.ForeignKey(
                            Author, 
                            on_delete=models.CASCADE, 
                            related_name='books'
                        )
    isbn      = models.CharField(max_length=20, null=False, unique=True, db_index=True)
    quantity  = models.IntegerField(default=200, null=False)
    slug      = models.SlugField(max_length=100, unique=True, blank=True)
    copy_type = models.CharField(
                            default=CopyType.HARD, 
                            null=False, 
                            choices=CopyType.choices, 
                            max_length=1
                        )
    price     = models.DecimalField(null=True, max_digits=8, decimal_places=2)
    image     = models.ImageField(
                            _("Image"), 
                            upload_to=product_image_path, 
                            null=True, 
                            blank=True
                        )

    class Meta:
        unique_together = ('slug', 'isbn')  
    
    def __str__(self):
        return self.title


class CustomerManager(models.Manager):
    def create_customer(self, **customer_data):
        try:
            with transaction.atomic():
                return self.create(**customer_data)
        except IntegrityError as e:
            raise IntegrityError(f"Failed to create customer with email {customer_data.get('email')}") from e
        except Exception as e:
            logger.error(f"Error creating customer: {e}")
            raise


class Customer(models.Model):
    f_name  = models.CharField(max_length=50, null=False)
    l_name  = models.CharField(max_length=50, null=False)
    email   = models.EmailField(unique=True, null=False, blank=False, db_index=True)
    
    objects = CustomerManager()

    def __str__(self):
        return f'{self.l_name}, {self.f_name}'


class Address(models.Model):
    customer            = models.ForeignKey(
                                    Customer,  
                                    on_delete=models.CASCADE, 
                                    related_name="addresses"
                                )
    street              = models.CharField(max_length=100)
    city                = models.CharField(max_length=50)
    state_or_region     = models.CharField(max_length=50)
    postal_code         = models.CharField(max_length=20)
    country             = models.CharField(max_length=50)
    is_default_shipping = models.BooleanField(default=False)
    is_default_billing  = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.street}, {self.city}, {self.country}"


class Order(models.Model):
    cust         = models.ForeignKey(
                                Customer, 
                                on_delete=models.CASCADE, 
                                related_name="orders"
                            )
    complete     = models.BooleanField(null=False, default=False)
    created_at   = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    orderNo      = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    def __str__(self):
        return f"{self.cust__l_name}-{self.orderNo}"


class OrderLine(models.Model):
    order    = models.ForeignKey(
                            Order, 
                            on_delete=models.CASCADE, 
                            related_name="products"
                        )
    book     = models.ForeignKey(
                            Book, 
                            on_delete=models.CASCADE, 
                            related_name="book_order"
                        )
    quantity = models.IntegerField(default=1, null=False, blank=True)

    
class CartManager(models.Manager):
    def get_active_cart(self, customer):
        cart, _ = self.get_or_create(customer=customer, status="active")
        return cart

    def add_cart_item(self, cart, product, quantity=1):
        pass 
    
    def remove_cart_item(self, cart, product, quantity=1):
        pass 


class Cart(models.Model):
    customer    = models.ForeignKey(
                                'Customer', 
                                null=True, 
                                blank=True,
                                on_delete=models.CASCADE,
                                related_name='carts'
                            )
    status      = models.CharField(max_length=20, default="active")
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    objects = CartManager()

    def __str__(self):
        return f"{self.customer} - {self.status}"


class CartItem(models.Model):
    cart    = models.ForeignKey(
                            Cart, 
                            related_name="items", 
                            on_delete=models.CASCADE
                        )
    product = models.ForeignKey(
                            'Book', 
                            on_delete=models.CASCADE
                        )
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('cart', 'product')  

    def __str__(self):
        return f"{self.product.title} x {self.quantity}"
