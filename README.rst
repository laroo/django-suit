=======================
Django Suit (fork)
=======================

.. image:: https://github.com/laroo/django-suit/actions/workflows/tests.yml/badge.svg
   :target: https://github.com/laroo/django-suit/actions/workflows/tests.yml

**Modern theme for Django admin interface**, forked from the unmaintained
upstream `darklow/django-suit <https://github.com/darklow/django-suit>`_
(via `mheijink/django-suit <https://gitlab.tudelft.nl/mheijink/django-suit>`_
on GitLab, originally a mirror of `mhindery/django-suit
<https://github.com/mhindery/django-suit>`_).

Compatibility
=============

=============== ===================
Django          Python
=============== ===================
4.2             3.11 - 3.13
5.2             3.11 - 3.14
6.0             3.12 - 3.14
=============== ===================

The test matrix runs on GitHub Actions for every push and pull request.

Installation
============

The package is not published on PyPI; install it from git:

.. code-block:: bash

    pip install "django-suit @ git+https://github.com/laroo/django-suit@master"

Or pin a release tag, e.g. ``@v0.4.0``.

Setup
=====

Add ``'suit'`` to ``INSTALLED_APPS`` **before** ``'django.contrib.admin'``:

.. code-block:: python

    INSTALLED_APPS = [
        'suit',
        'django.contrib.admin',
        ...
    ]

Optionally configure ``SUIT_CONFIG`` in settings (admin name, menu icons,
menu ordering, search url):

.. code-block:: python

    SUIT_CONFIG = {
        'ADMIN_NAME': 'My Admin',
        'MENU_ICONS': {'auth': 'icon-lock'},
    }

Demo project
============

A kitchen-sink demo exercising the widgets, form tabs, sortables, menu and
list filters lives in ``demo/``:

.. code-block:: bash

    cd demo
    pip install -r requirements.txt
    pip install -e ..
    python manage.py migrate
    python manage.py seed_demo
    python manage.py runserver

Open http://127.0.0.1:8000/admin/ and log in with ``admin`` / ``admin``.

Screenshots
===========

.. image:: docs/screenshots/admin_index.png
   :alt: Admin index with menu

.. image:: docs/screenshots/country_changelist.png
   :alt: Changelist with filters and date hierarchy

.. image:: docs/screenshots/country_changeform_general.png
   :alt: Change form with tabs and widgets

.. image:: docs/screenshots/showcase_changeform.png
   :alt: Widget kitchen sink

Upstream documentation
======================

* Project home: http://djangosuit.com/
* Live demo: http://djangosuit.com/admin/

License
=======

* Django Suit is licensed under `Creative Commons Attribution-NonCommercial 3.0 <http://creativecommons.org/licenses/by-nc/3.0/>`_ license.
* Licence Summary: http://creativecommons.org/licenses/by-nc/3.0/
