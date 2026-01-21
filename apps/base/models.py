from django.db import models

# Create your models here.

class Settings(models.Model):
    res_name = models.CharField(max_length=255, verbose_name="Название ресторана")
    address = models.CharField(max_length=255, verbose_name="Адрес ресторана")
    phone = models.CharField(max_length=20, verbose_name="Телефон ресторана")
    email = models.EmailField(verbose_name="Email ресторана")
    working_hours = models.CharField(max_length=100, verbose_name="Время работы ")  
    instagram = models.URLField(verbose_name="Instagram ресторана")
    watsapp = models.URLField( verbose_name="WhatsApp ресторана")
    telegram = models.URLField(  verbose_name="Telegram ресторана") 
    logo = models.ImageField(verbose_name="Логотип ресторана") 

    class Menu(models.Model):
        title = models.CharField(max_length=100, verbose_name="Название блюда")
        description = models.TextField(verbose_name="Описание блюда")
        price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Цена")

    def __str__(self):
        return self.res_name 
    
    class Metta:
        verbose_name = "Настройка"
        verbose_name_plural = "Настройки" 