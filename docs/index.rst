Django Suit documentation
=========================

**Django Suit - Modern theme for Django admin interface**.

About
-----

Django Suit is alternative theme/skin/extension for `Django <http://www.djangoproject.com>`_ admin app (administration interface).

This is the documentation of the `laroo/django-suit <https://github.com/laroo/django-suit>`_ fork. The website and demo of the original project (``djangosuit.com``) are offline, so links to them no longer work.

Licence
-------

* Django Suit is licensed under `Creative Commons Attribution-NonCommercial 3.0 <http://creativecommons.org/licenses/by-nc/3.0/>`_ license.


Resources
---------

* Github: https://github.com/laroo/django-suit
* Demo project: `demo/ <https://github.com/laroo/django-suit/tree/master/demo>`_
* Changelog: `CHANGELOG.rst <https://github.com/laroo/django-suit/blob/master/CHANGELOG.rst>`_
* Supported versions: `Compatibility <https://github.com/laroo/django-suit#compatibility>`_
* Original project: https://github.com/darklow/django-suit
* `Supported apps`_


Preview
-------

.. image:: _static/img/django-suit.png
   :alt: Django Suit Preview


Getting Started
===============

.. toctree::
   :maxdepth: 2

   getting_started
   configuration


Features
========

Widgets
-------

There are handy widgets included in Django Suit.

.. toctree::
   :maxdepth: 3

   widgets


Sortables
---------

Sortables are handy admin tools for ordering different lists.

.. toctree::
   :maxdepth: 3

   sortables


Form tabs
---------

Form tabs help you organize form fieldsets and inlines into tabs.

.. toctree::
   :maxdepth: 1

   form_tabs


Form includes
-------------

Django Suit provides handy shortcut to include templates into forms.

.. toctree::
   :maxdepth: 3

   form_includes


List attributes
---------------

Using few callable helpers you can customize change list row and cell attributes based on object instance variables.

.. toctree::
   :maxdepth: 3

   list_attributes


Wysiwyg editors
---------------

How to use wysiwyg editors in Django Suit.

.. toctree::
   :maxdepth: 3

   wysiwyg


JavaScript and CSS
------------------

.. toctree::
   :maxdepth: 3

   js_css


Support
=======

* Github: Use `django-suit github issues <https://github.com/laroo/django-suit/issues>`_, if you have any problems using Django Suit.


Examples
--------

See the `demo project <https://github.com/laroo/django-suit/tree/master/demo>`_ for working examples of the features in this documentation.


Supported apps
--------------

Besides Django admin, Django Suit supports following third-party apps:

* `django-cms <https://github.com/divio/django-cms>`_ (v2.3.5 - v2.4.3) - `Example <http://djangosuit.com/admin/cms/page/>`_ `Read notes <https://github.com/darklow/django-suit/issues/77>`_
* `django-filer <https://github.com/stefanfoulis/django-filer>`_ (since v0.9.4) - `Example <http://djangosuit.com/admin/filer/folder/>`_
* `django-mptt <https://github.com/django-mptt/django-mptt/>`_ - `Example <http://djangosuit.com/admin/examples/category/>`_
* `django-reversion <https://github.com/etianen/django-reversion>`_ - `Example <http://djangosuit.com/admin/examples/reversioneditem/>`_
* `django-import-export <https://github.com/bmihelac/django-import-export>`_ - `Example <http://djangosuit.com/admin/examples/importexportitem/>`_
* Suggest other popular apps you would like to be supported `here <https://github.com/darklow/django-suit/issues/3>`_

.. important:: If you are using third-party apps with special admin support (like django-cms) you also need to add ``'suit'`` before ``'cms'`` in the list of ```INSTALLED_APPS``` in your ```settings.py``` file.


Contributing
============

.. toctree::
   :maxdepth: 3

   contributing
