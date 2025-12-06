
from django import forms
from .models import DetalleVenta

class DetalleVentaForm(forms.ModelForm):
    class Meta:
        model = DetalleVenta
        fields = ['ventaid', 'libroid', 'cantidad', 'preciounitario', 'iva']
