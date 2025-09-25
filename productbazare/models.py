from django.db import models
from django.core.validators import MinLengthValidator

class Registeracount(models.Model):
    name = models.CharField(max_length=150, verbose_name="সম্পূর্ণ নাম")
    contact = models.CharField(max_length=15, verbose_name="মোবাইল নম্বর")
    address = models.TextField(verbose_name="সম্পূর্ণ ঠিকানা")
    profile_pic = models.ImageField(upload_to='profile_pics/', blank=True, null=True, verbose_name="প্রোফাইল ছবি")
    password = models.CharField(
        max_length=128,
        verbose_name="পাসওয়ার্ড",
        validators=[MinLengthValidator(8)]
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.contact}"
# Product model for items to buy/sell
class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# Order model for tracking purchases
class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    buyer_name = models.CharField(max_length=150)
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order of {self.quantity} x {self.product.name} by {self.buyer_name}"
