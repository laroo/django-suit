from django.contrib import admin
from django.forms import ModelForm, RadioSelect

from suit.admin import SortableModelAdmin, SortableTabularInline, SortableStackedInline
from suit.widgets import AutosizedTextarea, EnclosedInput, HTML5Input, \
    LinkedSelect, SuitDateWidget, SuitTimeWidget, SuitSplitDateTimeWidget

from .models import Continent, Country, City, Showcase

admin.site.site_header = 'Django Suit Demo'


class CityInlineForm(ModelForm):
    class Meta:
        widgets = {
            'area': EnclosedInput(prepend='icon-globe', append='km<sup>2</sup>'),
            'population': EnclosedInput(prepend='icon-user'),
        }


class CityInline(admin.TabularInline):
    form = CityInlineForm
    model = City
    extra = 0
    verbose_name_plural = 'Cities'
    suit_classes = 'suit-tab suit-tab-cities'
    suit_form_inlines_hide_original = True


class StackedCityInline(SortableStackedInline):
    model = City
    fk_name = 'country'
    extra = 1
    verbose_name_plural = 'Cities (SortableStackedInline example)'
    suit_classes = 'suit-tab suit-tab-cities'
    sortable = 'order'


class CountryForm(ModelForm):
    class Meta:
        widgets = {
            'area': EnclosedInput(
                prepend='icon-globe', append='km<sup>2</sup>',
                attrs={'placeholder': 'Country area'}),
            'population': EnclosedInput(
                prepend='icon-user',
                append='<button class="btn" type="button" '
                       'onclick="alert(\'html append example\')">Lookup</button>',
                attrs={'placeholder': 'Human population'}),
            'description': AutosizedTextarea,
            'architecture': AutosizedTextarea,
        }


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    form = CountryForm
    search_fields = ('name', 'code')
    list_display = ('name', 'code', 'continent', 'independence_day')
    list_filter = ('continent', 'independence_day', 'code')
    list_select_related = True
    date_hierarchy = 'independence_day'
    inlines = (CityInline, StackedCityInline)
    readonly_fields = ('code',)

    fieldsets = [
        (None, {
            'classes': ('suit-tab suit-tab-general',),
            'fields': ['name', 'code', 'continent', 'independence_day']
        }),
        ('Statistics', {
            'classes': ('suit-tab suit-tab-general',),
            'description': 'EnclosedInput widget examples',
            'fields': ['area', 'population']}),
        ('Autosized textarea', {
            'classes': ('suit-tab suit-tab-general',),
            'description': 'AutosizedTextarea - height adapts to user input',
            'fields': ['description']}),
        ('Architecture', {
            'classes': ('suit-tab suit-tab-cities',),
            'description': 'Tabs can contain fieldsets and inlines',
            'fields': ['architecture']}),
    ]

    suit_form_tabs = (
        ('general', 'General'),
        ('cities', 'Cities'),
        ('info', 'Info on tabs')
    )

    suit_form_includes = (
        ('admin/demo/country/tab_docs.html', 'middle', 'info'),
    )


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    form = CityInlineForm
    list_display = ('name', 'country', 'is_capital', 'population')
    list_filter = ('is_capital', 'country')
    search_fields = ('name',)


class CountryInlineForm(ModelForm):
    class Meta:
        widgets = {
            'area': EnclosedInput(prepend='icon-globe', append='km<sup>2</sup>'),
        }


class CountryInline(SortableTabularInline):
    form = CountryInlineForm
    model = Country
    fields = ('name', 'code', 'population', 'continent')
    extra = 1
    verbose_name_plural = 'Countries (SortableTabularInline example)'
    sortable = 'order'
    show_change_link = True


@admin.register(Continent)
class ContinentAdmin(SortableModelAdmin):
    list_display = ('name',)
    sortable = 'order'
    inlines = (CountryInline,)


class ShowcaseForm(ModelForm):
    class Meta:
        widgets = {
            'price': EnclosedInput(prepend='icon-shopping-cart', append='$'),
            'email': HTML5Input(input_type='email'),
            'homepage': HTML5Input(input_type='url'),
            'textfield': AutosizedTextarea,
            'date': SuitDateWidget,
            'time_only': SuitTimeWidget,
            'date_and_time': SuitSplitDateTimeWidget,
            'horizontal_choices': RadioSelect,
        }


@admin.register(Showcase)
class ShowcaseAdmin(admin.ModelAdmin):
    form = ShowcaseForm
    readonly_fields = ('readonly_field',)
    list_display = ('name', 'date', 'horizontal_choices', 'boolean')

    fieldsets = [
        (None, {
            'fields': ['name', 'help_text', 'price', 'email', 'homepage']}),
        ('Widgets', {
            'description': 'Suit widget examples',
            'fields': ['textfield', 'readonly_field', 'date', 'time_only',
                       'date_and_time']}),
        ('Choices and booleans', {
            'fields': ['boolean', 'boolean_with_help', 'horizontal_choices',
                       'vertical_choices', 'multiple_choice']}),
    ]
