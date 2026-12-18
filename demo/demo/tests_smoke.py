"""
Smoke tests: render every admin page type.

Template breakage is the most common symptom of a new Django version, so
these tests hit each page and assert suit markup is present rather than
checking details.
"""
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase

from demo.models import City, Continent, Country, Showcase


class AdminSmokeTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_demo', verbosity=0)

    def setUp(self):
        user = get_user_model().objects.get(username='admin')
        self.client.force_login(user)

    def assertAdminPage(self, url, *markers):
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200, url)
        content = response.content.decode()
        # Rendered via suit's admin/base.html
        self.assertIn('suit-columns', content, url)
        for marker in markers:
            self.assertIn(marker, content, url)
        return response

    def test_login_page(self):
        self.client.logout()
        response = self.client.get('/admin/login/')
        self.assertEqual(response.status_code, 200)

    def test_admin_index(self):
        self.assertAdminPage('/admin/', 'suit-left')

    def test_password_change(self):
        self.assertAdminPage('/admin/password_change/')

    def test_country_changelist(self):
        self.assertAdminPage(
            '/admin/demo/country/', 'id="result_list"', 'search-filter')

    def test_country_changelist_filtered(self):
        continent = Continent.objects.first()
        self.assertAdminPage(
            '/admin/demo/country/?continent=%s' % continent.pk,
            'id="result_list"')

    def test_country_changelist_search(self):
        self.assertAdminPage(
            '/admin/demo/country/?q=nether', 'id="result_list"')

    def test_country_changelist_sort(self):
        self.assertAdminPage('/admin/demo/country/?o=2', 'id="result_list"')

    def test_country_add_form(self):
        self.assertAdminPage('/admin/demo/country/add/', 'suit_form_tabs')

    def test_country_change_form(self):
        country = Country.objects.first()
        response = self.assertAdminPage(
            '/admin/demo/country/%s/change/' % country.pk,
            'suit_form_tabs', 'nav-tabs-suit', 'suit-tab', 'input-append')
        # suit_form_includes template injected into the 'info' tab
        self.assertIn('suit_form_includes example',
                      response.content.decode())
        # Tabular + stacked inlines rendered
        self.assertIn('inline-group', response.content.decode())

    def test_country_delete_confirmation(self):
        country = Country.objects.last()
        self.assertAdminPage('/admin/demo/country/%s/delete/' % country.pk)

    def test_country_history(self):
        country = Country.objects.first()
        self.assertAdminPage('/admin/demo/country/%s/history/' % country.pk)

    def test_city_pages(self):
        city = City.objects.first()
        self.assertAdminPage('/admin/demo/city/', 'id="result_list"')
        self.assertAdminPage('/admin/demo/city/add/', 'input-append')
        self.assertAdminPage(
            '/admin/demo/city/%s/change/' % city.pk, 'input-append')

    def test_continent_changelist_sortable(self):
        # SortableModelAdmin: sortable column gets the suit-sortable widget
        self.assertAdminPage('/admin/demo/continent/', 'suit-sortable')

    def test_continent_change_form(self):
        continent = Continent.objects.first()
        self.assertAdminPage(
            '/admin/demo/continent/%s/change/' % continent.pk,
            'inline-group')

    def test_showcase_change_form_widgets(self):
        showcase = Showcase.objects.first()
        response = self.assertAdminPage(
            '/admin/demo/showcase/%s/change/' % showcase.pk)
        content = response.content.decode()
        # Suit widgets render their markup
        for marker in ('autosize', 'vDateField', 'vTimeField',
                       'input-append', 'icon-calendar', 'icon-time'):
            self.assertIn(marker, content)
        # Readonly field rendered as text, not an input
        self.assertIn('Some value here', content)

    def test_auth_user_changelist(self):
        self.assertAdminPage('/admin/auth/user/', 'id="result_list"')

    def test_auth_user_change_form(self):
        user = get_user_model().objects.get(username='admin')
        self.assertAdminPage('/admin/auth/user/%s/change/' % user.pk)

    def test_admin_logout(self):
        self.client.post('/admin/logout/')
        response = self.client.get('/admin/')
        self.assertEqual(response.status_code, 302)

    def test_anonymous_redirect(self):
        self.client.logout()
        response = self.client.get('/admin/demo/country/')
        self.assertEqual(response.status_code, 302)
