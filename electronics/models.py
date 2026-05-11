from django.db import models


class Electronic(models.Model):
    ELECTRONIC_CATEGORIES = [
        ("tv",  "Television"),
        ("laptop",  "Laptop"),
        ("smartphone",  "Smartphone"),
        ("tablet",  "Tablet"),
        ("camera",  "Camera"),
        ("audio",  "Audio Equipment"),
        ("gaming",  "Gaming Console"),
        ("wearable",  "Wearable Technology"),
        ("home_appliance",  "Home Appliance"),
    ]


    name = models.CharField(max_length=100, verbose_name="Electronic Name")
    description = models.TextField(verbose_name="Description")
    price = models.DecimalField(max_digits=10, decimal_places=2,  verbose_name="Electronic Price")
    category = models.CharField(max_length=30, choices=ELECTRONIC_CATEGORIES,  default="tv",  verbose_name="Electronic Category")

    def __str__(self):
        return self.name 
    

    class Meta:
        verbose_name = "Electronic"
        verbose_name_plural = "Electronics"