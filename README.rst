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

The package is not published on PyPI. Install a release tag from git.

pip:

.. code-block:: bash

    pip install "django-suit @ git+https://github.com/laroo/django-suit@v0.4.4"

Poetry:

.. code-block:: bash

    poetry add "django-suit @ git+https://github.com/laroo/django-suit@v0.4.4"

uv:

.. code-block:: bash

    uv add "django-suit @ git+https://github.com/laroo/django-suit@v0.4.4"

Use ``@master`` instead of the tag for the latest unreleased code.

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

Documentation
=============

https://laroo.github.io/django-suit/

GitHub Actions publishes the docs of ``master`` and of each release from
``v0.4.4``. To build the same site locally:

.. code-block:: bash

    pip install -r docs/requirements.txt
    docs/build_site.sh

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

These were the links of the original project. They are offline and kept only
for reference:

* Project home: ``http://djangosuit.com/``
* Live demo: ``http://djangosuit.com/admin/``

Releasing
=========

Update ``VERSION`` in ``suit/__init__.py`` and add an entry to
``CHANGELOG.rst``. After the merge to ``master``, GitHub Actions creates the
matching ``v<VERSION>`` tag. If the tag already exists, no tag is created.

License
=======

* Django Suit is licensed under `Creative Commons Attribution-NonCommercial 3.0 <http://creativecommons.org/licenses/by-nc/3.0/>`_ license.
* Licence Summary: http://creativecommons.org/licenses/by-nc/3.0/
