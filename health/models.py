from django.db import models


class HealthRecord(models.Model):
    """Запись медицинских данных в БД."""

    GENDER_CHOICES = [
        ('male', 'Мужской'),
        ('female', 'Женский'),
    ]

    full_name = models.CharField('ФИО', max_length=150)
    age = models.PositiveSmallIntegerField('Возраст')
    gender = models.CharField('Пол', max_length=10, choices=GENDER_CHOICES)
    weight = models.FloatField('Вес (кг)')
    height = models.FloatField('Рост (см)')
    heart_rate = models.PositiveSmallIntegerField('Пульс')
    blood_sugar = models.FloatField('Сахар')
    saturation = models.PositiveSmallIntegerField('Сатурация')

    created_at = models.DateTimeField('Создано', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Запись'
        verbose_name_plural = 'Записи'

    def __str__(self):
        return f'{self.full_name} ({self.age} лет)'

    @classmethod
    def exists_duplicate(cls, data: dict) -> bool:
        """Проверка на дубликат по всем бизнес-полям."""
        return cls.objects.filter(
            full_name=data['full_name'],
            age=data['age'],
            gender=data['gender'],
            weight=data['weight'],
            height=data['height'],
            heart_rate=data['heart_rate'],
            blood_sugar=data['blood_sugar'],
            saturation=data['saturation'],
        ).exists()