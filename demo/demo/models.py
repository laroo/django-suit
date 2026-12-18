from django.db import models


class Continent(models.Model):
    name = models.CharField(max_length=256)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ('name',)


class Country(models.Model):
    continent = models.ForeignKey(Continent, null=True, on_delete=models.CASCADE)
    name = models.CharField(max_length=256)
    code = models.CharField(
        max_length=2,
        help_text='ISO 3166-1 alpha-2 - two character country code')
    independence_day = models.DateField(blank=True, null=True)
    area = models.BigIntegerField(blank=True, null=True)
    population = models.BigIntegerField(blank=True, null=True)
    description = models.TextField(
        blank=True, help_text='Try and enter few some more lines')
    architecture = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ('name',)
        verbose_name_plural = 'Countries'


class City(models.Model):
    name = models.CharField(max_length=64)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    is_capital = models.BooleanField()
    area = models.BigIntegerField(blank=True, null=True)
    population = models.BigIntegerField(blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Cities'
        unique_together = ('name', 'country')


class Showcase(models.Model):
    TYPE_CHOICES = ((1, 'Awesome'), (2, 'Good'), (3, 'Normal'), (4, 'Bad'))
    TEMP_CHOICES = ((1, 'Hot'), (2, 'Normal'), (3, 'Cold'))

    name = models.CharField(max_length=64)
    help_text = models.CharField(
        max_length=64, help_text='Enter fully qualified name')
    price = models.DecimalField(
        max_digits=10, decimal_places=2, blank=True, null=True,
        help_text='EnclosedInput with prepend/append')
    email = models.EmailField(blank=True)
    homepage = models.URLField(blank=True)
    textfield = models.TextField(
        blank=True, verbose_name='Autosized textfield',
        help_text='AutosizedTextarea - height adapts to user input')
    readonly_field = models.CharField(max_length=127, default='Some value here')
    date = models.DateField(blank=True, null=True, verbose_name='SuitDateWidget')
    time_only = models.TimeField(
        blank=True, null=True, verbose_name='SuitTimeWidget')
    date_and_time = models.DateTimeField(
        blank=True, null=True, verbose_name='SuitSplitDateTimeWidget')
    boolean = models.BooleanField(default=True)
    boolean_with_help = models.BooleanField(
        default=False, help_text='Boolean field with help text')
    horizontal_choices = models.SmallIntegerField(
        choices=TYPE_CHOICES, default=1,
        help_text='Horizontal choices look like this')
    vertical_choices = models.SmallIntegerField(
        choices=TEMP_CHOICES, default=2,
        help_text='Vertical choices look like this')
    multiple_choice = models.SmallIntegerField(
        choices=TYPE_CHOICES, default=1,
        help_text='Standard select widget')

    def __str__(self):
        return self.name
