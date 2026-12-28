from setuptools import find_namespace_packages, setup

with open("README.rst", "r") as fh:
    long_description = fh.read()

setup(
    name='django-suit',
    version=__import__('suit').VERSION,
    description='Modern theme for Django admin interface.',
    long_description=long_description,
    long_description_content_type="text/x-rst",
    author='Kaspars Sprogis (darklow), forked by @mhindery',
    author_email='info@djangosuit.com',
    license='CC-BY-NC-3.0',
    url='http://djangosuit.com',
    packages=find_namespace_packages(include=['suit', 'suit.*'], exclude=['suit.tests', 'suit.tests.*']),
    install_requires=[
        'Django>=4.2,<7.0',
    ],
    python_requires='>=3.11',
    zip_safe=False,
    include_package_data=True,
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Framework :: Django',
        'Intended Audience :: Developers',
        'Intended Audience :: System Administrators',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Programming Language :: Python :: 3.14',
        'Environment :: Web Environment',
        'Topic :: Software Development',
        'Topic :: Software Development :: User Interfaces',
    ]
)
