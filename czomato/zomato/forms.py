from django import forms
from .models import Product,Order,Customer
class ProductForm(forms.ModelForm):
    class Meta:
        model=Product
        fields='__all__'  
class OrderForm(forms.ModelForm):
    class Meta:
        model=Order
        fields='__all__'
class CustomerForm(forms.ModelForm):
    class Meta:
        model=Customer
        fields='__all__'                  
