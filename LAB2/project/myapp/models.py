
# Create your models here.
from django.db import models

class ProductionTask(models.Model):
    product_name = models.CharField(
        max_length=150,
        verbose_name='Наименование продукции'
    )
    planned_quantity = models.PositiveIntegerField(
        verbose_name='Плановое количество'
    )
    actual_quantity = models.PositiveIntegerField(
        default=0,
        verbose_name='Фактическое количество'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    def __str__(self):
        return self.product_name

    @property
    def difference(self):
        return self.actual_quantity - self.planned_quantity

    @property
    def completion_percent(self):
        if self.planned_quantity == 0:
            return 0
        return round(
            self.actual_quantity / self.planned_quantity * 100, 2
        )
