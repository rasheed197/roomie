# widgets.py
from django import forms

class CustomRadioSelect(forms.RadioSelect):
    def create_option(self, name, value, label, selected, index, subindex=None, attrs=None):
        option_dict = super().create_option(name, value, label, selected, index, subindex=subindex, attrs=attrs)
        option_dict['attrs']['data-text'] = label
        return option_dict
