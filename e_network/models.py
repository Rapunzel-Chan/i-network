# Create your models here.
from django.core.validators import DecimalValidator, MinValueValidator
from django.db import models
from rest_framework.exceptions import ValidationError


class Product(models.Model):
    name = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    release_date = models.DateField()

    def __str__(self):
        return f"{self.name} {self.model}"


class NetworkElement(models.Model):
    LEVEL_CHOICES = [
        (0, "Завод"),
        (1, "Розничная сеть"),
        (2, "Индивидуальный предприниматель"),
    ]

    name = models.CharField(max_length=100)
    level = models.PositiveSmallIntegerField(choices=LEVEL_CHOICES, editable=False)
    email = models.EmailField()
    country = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    street = models.CharField(max_length=100)
    house_number = models.CharField(max_length=10)
    products = models.ManyToManyField(Product, related_name="elements")
    supplier = models.ForeignKey("self", on_delete=models.SET_NULL, null=True, blank=True)
    debt = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0), DecimalValidator(10, 2)],
        null=True,
        blank=True,
        default=0,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.supplier is None:
            level = 0
        else:
            if self.supplier == self:
                raise ValidationError("Поставщик не может ссылаться сам на себя.")
            level = self.supplier.level + 1
        if level > 2:
            raise ValidationError("Иерархия поддерживает только 3 уровня: 0, 1, 2.")
        self.level = level

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.get_level_display()})"
