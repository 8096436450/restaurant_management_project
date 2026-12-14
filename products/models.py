from django.db import models

class Item(models.Model):
    CATEGORY_CHOICES = [
        ('starters', 'Starters'), ('main-course', 'Main Course'),
        ('breads', 'Breads'), ('desserts', 'Desserts'), ('drinks', 'Drinks'),
    ]
    item_name = models.CharField(max_length=150)
    item_description = models.TextField(blank=True)
    item_price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='main-course')
    image = models.URLField(blank=True)
    is_available = models.BooleanField(default=True)
    is_vegetarian = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['category', 'item_name']
        verbose_name = 'Menu item'
        verbose_name_plural = 'Menu items'

    def __str__(self):
        return self.item_name
