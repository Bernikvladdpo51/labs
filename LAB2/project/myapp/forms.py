from django import forms
from .models import ProductionTask

class ProductionTaskForm(forms.ModelForm):
    class Meta:
        model = ProductionTask
        fields = [
            'product_name',
            'planned_quantity',
            'actual_quantity'
        ]
