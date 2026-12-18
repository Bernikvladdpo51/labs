from django.test import TestCase
from .models import ProductionTask

class ProductionTests(TestCase):
    def test_empty(self):
        self.assertContains(self.client.get('/myapp/'), 'отсутствуют')

    def test_create(self):
        r = self.client.post('/myapp/add/',dict(product_name='Хлеб',
            planned_quantity=250, actual_quantity=199))
        self.assertRedirects(r,'/myapp/')
        task = ProductionTask.objects.get()
        self.assertEqual(task.difference,-51)
        self.assertEqual(task.completion_percent,79.6)

    def test_zero(self):
        self.assertEqual(ProductionTask(planned_quantity=0,
            actual_quantity=1).completion_percent,0)

    def test_negative(self):
        self.client.post('/myapp/add/',dict(product_name='Хлеб',
            planned_quantity=-1,actual_quantity=2))
        self.assertFalse(ProductionTask.objects.exists())
