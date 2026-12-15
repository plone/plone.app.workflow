from pathlib import Path
from setuptools import setup

version = "6.1.0.dev0"

long_description = (
    f"{Path('README.rst').read_text()}\n{Path('CHANGES.rst').read_text()}"
)

setup(
    name="plone.app.workflow",
    version=version,
    description="workflow and security settings for Plone",
    long_description=long_description,
    long_description_content_type="text/x-rst",
    # Get more strings from
    # https://pypi.org/classifiers/
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Web Environment",
        "Framework :: Plone",
        "Framework :: Plone :: 6.2",
        "Framework :: Plone :: Core",
        "Framework :: Zope :: 5",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Programming Language :: Python :: 3.15",
    ],
    keywords="workflow sharing plone",
    author="Plone Foundation",
    author_email="plone-developers@lists.sourceforge.net",
    project_urls={
        "Source": "https://github.com/plone/plone.app.workflow",
        "Issues": "https://github.com/plone/Products.CMFPlone/issues",
        "Changelog": "https://github.com/plone/plone.app.workflow/blob/6.x/CHANGES.rst",
    },
    license_expression="GPL-2.0-only",
    include_package_data=True,
    zip_safe=False,
    python_requires=">=3.11",
    extras_require=dict(
        test=[
            "borg.localrole",
            "five.localsitemanager",
            "plone.app.testing",
            "plone.testing",
        ]
    ),
    install_requires=[
        "persistent",
        "plone.base",
        "plone.i18n",
        "plone.memoize",
        "Products.statusmessages",
        "Products.DCWorkflow",
        "Products.GenericSetup",
        "Zope",
    ],
)
