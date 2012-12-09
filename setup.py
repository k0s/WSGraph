"""
setup packaging script for WSGraph
"""

import os

version = "0.0"
dependencies = ['MakeItSo', 'webob']

# allow use of setuptools/distribute or distutils
kw = {}
try:
    from setuptools import setup
    kw['entry_points'] = """
      [console_scripts]
      WSGraph = WSGraph.main:main
      WSGraph-template = WSGraph.template:main
"""
    kw['install_requires'] = dependencies
except ImportError:
    from distutils.core import setup
    kw['requires'] = dependencies

try:
    here = os.path.dirname(os.path.abspath(__file__))
    description = file(os.path.join(here, 'README.txt')).read()
except IOError:
    description = ''


setup(name='WSGraph',
      version=version,
      description="WSGI graph server",
      long_description=description,
      classifiers=[], # Get strings from http://www.python.org/pypi?%3Aaction=list_classifiers
      author='Jeff Hammel',
      author_email='jhammel@mozilla.com',
      url='http://k0s.org/hg/WSGraph',
      license='',
      packages=['wsgraph'],
      include_package_data=True,
      zip_safe=False,
      **kw
      )

