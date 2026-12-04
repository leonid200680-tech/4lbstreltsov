from django import forms
from .models import HealthRecord


class HealthRecordForm(forms.ModelForm):
    """Форма для сохранения в БД (на базе модели)."""

    full_name = forms.CharField(
        label='ФИО', max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    age = forms.IntegerField(
        label='Возраст', min_value=0, max_value=120,
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
    )
    gender = forms.ChoiceField(
        label='Пол', choices=HealthRecord.GENDER_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    weight = forms.FloatField(
        label='Вес (кг)', min_value=1, max_value=400,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
    )
    height = forms.FloatField(
        label='Рост (см)', min_value=19, max_value=250,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
    )
    heart_rate = forms.IntegerField(
        label='Пульс', min_value=50, max_value=240,
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
    )
    blood_sugar = forms.FloatField(
        label='Сахар (ммоль/л)', min_value=0,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
    )
    saturation = forms.IntegerField(
        label='Сатурация (%)', min_value=0, max_value=100,
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
    )

    class Meta:
        model = HealthRecord
        fields = ['full_name', 'age', 'gender', 'weight', 'height',
                  'heart_rate', 'blood_sugar', 'saturation']


class RecordForm(forms.Form):
    """Форма для сохранения в файл (та же, но без модели)."""

    full_name = forms.CharField(label='ФИО', max_length=150,
                                widget=forms.TextInput(attrs={'class': 'form-control'}))
    age = forms.IntegerField(label='Возраст', min_value=0, max_value=120,
                             widget=forms.NumberInput(attrs={'class': 'form-control'}))
    gender = forms.ChoiceField(label='Пол', choices=HealthRecord.GENDER_CHOICES,
                               widget=forms.Select(attrs={'class': 'form-control'}))
    weight = forms.FloatField(label='Вес', min_value=1, max_value=400,
                              widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}))
    height = forms.FloatField(label='Рост', min_value=19, max_value=250,
                              widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}))
    heart_rate = forms.IntegerField(label='Пульс', min_value=50, max_value=240,
                                    widget=forms.NumberInput(attrs={'class': 'form-control'}))
    blood_sugar = forms.FloatField(label='Сахар', min_value=0,
                                   widget=forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}))
    saturation = forms.IntegerField(label='Сатурация', min_value=0, max_value=100,
                                    widget=forms.NumberInput(attrs={'class': 'form-control'}))