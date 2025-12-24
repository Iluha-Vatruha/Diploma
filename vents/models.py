from django.db import models

from django.db.models.signals import post_save
from django.dispatch import receiver

from datetime import datetime

# Create your models here.

class Vent(models.Model): 
    title = models.TextField("Название", null=True)

    picture = models.ImageField("Изображение", null=True, upload_to="vents")

    class Meta: 
        verbose_name = "Деталь"
        verbose_name_plural = "Детали"

    def __str__(self):
        return f"{self.title}"

class Characteristic(models.Model): 
    title = models.TextField("Название", null=True)

    class Meta: 
        verbose_name = "Характеристика"
        verbose_name_plural = "Характеристики"

    def __str__(self):
        return f"{self.title}"

class VentCharacteristics(models.Model): 
    vent = models.ForeignKey("Vent", on_delete=models.CASCADE, null=True)
    characteristic = models.ForeignKey("Characteristic", on_delete=models.CASCADE, null=True)

    class Meta: 
        verbose_name = "Характеристика детали"
        verbose_name_plural = "Характеристики деталей"

class List(models.Model):
    user = models.ForeignKey("auth.User", verbose_name="Пользователь", on_delete=models.CASCADE, null=True, related_name="user_list")

    class Meta: 
        verbose_name = "Корзина"
        verbose_name_plural = "Корзины"

    def __str__(self):
        return f"Корзина пользователя {self.user.username}"

class ListItem(models.Model):
    list = models.ForeignKey("List", on_delete=models.CASCADE, null=True)
    vent = models.ForeignKey("Vent", on_delete=models.CASCADE, null=True)
    quantity = models.IntegerField("Количество")

    class Meta: 
        verbose_name = "Элемент корзины"
        verbose_name_plural = "Элементы корзин"

    def __str__(self):
        return f"{self.list}- {self.vent}"

class ListItemCharacteristics(models.Model):
    listItem = models.ForeignKey("ListItem", on_delete=models.CASCADE, null=True)
    characteristic = models.ForeignKey("Characteristic", on_delete=models.CASCADE, null=True)
    value = models.TextField("Значение")

    class Meta: 
        verbose_name = "Характеристика элемента корзины"
        verbose_name_plural = "Характеристики элементов корзины"

    def __str__(self):
        return f"{self.listItem}- {self.characteristic}"

class Status(models.Model):
    title = models.TextField("Название")
    level = models.IntegerField("Код статуса", default=0)

    class Meta: 
        verbose_name = "Статус"
        verbose_name_plural = "Статусы"

    def __str__(self):
        return f"{self.title}"

class Order(models.Model):
    status = models.ForeignKey("Status", on_delete=models.CASCADE, null=True)

    user = models.ForeignKey("auth.User", verbose_name="Пользователь", on_delete=models.CASCADE, null=True, related_name="user_order")

    doc = models.FileField("Проектная документация", null=True, blank=True, upload_to="vents")
    task = models.FileField("Техническое задание", null=True, blank=True, upload_to="vents")
    comment = models.TextField("Комментарии", null=True, blank=True)
    payment_receipt = models.FileField("Чек оплаты", null=True, blank=True, upload_to="vents")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta: 
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"

class OrderItem(models.Model):
    order = models.ForeignKey("Order", on_delete=models.CASCADE, null=True)
    vent = models.ForeignKey("Vent", on_delete=models.CASCADE, null=True)
    quantity = models.IntegerField("Количество")

    class Meta:
        verbose_name = "Элемент заказа"
        verbose_name_plural = "Элементы заказов"

    def __str__(self):
        return f"Заказ {self.order}, деталь {self.vent}"

class OrderItemCharacteristics(models.Model):
    orderItem = models.ForeignKey("OrderItem", on_delete=models.CASCADE, null=True)
    characteristic = models.ForeignKey("Characteristic", on_delete=models.CASCADE, null=True)
    value = models.TextField("Значение")

    class Meta:
        verbose_name = "Характеристика элемента заказа"
        verbose_name_plural = "Характеристики элементов заказа"
    
    def __str__(self):
        return f"Элемент заказа {self.orderItem}, характеристика {self.characteristic}"

class Role(models.Model):
    level = models.IntegerField("Уровень")

    title = models.TextField("Название")

    class Meta: 
        verbose_name = "Роль"
        verbose_name_plural = "Роли"

    def __str__(self):
        return f"{self.level}- {self.title}"

class Profile(models.Model):
    user = models.OneToOneField("auth.User", on_delete=models.CASCADE)  # Внешний ключ на пользователя

    role = models.ForeignKey("Role", on_delete=models.CASCADE, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)  # Номер телефона

    verification_code = models.TextField("Код верификации", default=0)

    is_verificated = models.BooleanField("Верифицирован", default=False)

    class Meta: 
        verbose_name = "Доп информация пользователя"
        verbose_name_plural = "Доп информация пользователей"

    def __str__(self):
        return f"{self.user.username}"
    
@receiver(post_save, sender="auth.User")
def create_profile(sender, instance, created, **kwargs):
    """Создание профиля пользователя при создании пользователя."""
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender="auth.User")
def save_profile(sender, instance, **kwargs):
    """Сохранение профиля пользователя при сохранении пользователя."""
    instance.profile.save()