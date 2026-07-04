from setuptools import setup, find_packages

version = '0.2.0'

setup(
    name="helga-britcoin",
    version=version,
    description=('Britcoin plugin for Helga chat bot'),
    long_description=open('README.rst').read(),
    long_description_content_type='text/x-rst',
    classifiers=[
        'Development Status :: 4 - Beta',
        'License :: OSI Approved :: GNU General Public License v3 (GPLv3)',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ],
    keywords='irc bot britcoin helga plugin',
    author='Justin Caratzas',
    author_email='bigjust@lambdaphil.es',
    license='LICENSE',
    packages=find_packages(),
    python_requires='>=3.8',
    install_requires=(
        'helga>=2.0',
        'humanize',
    ),
    include_package_data=True,
    py_modules=['helga_britcoin'],
    zip_safe=True,
    entry_points=dict(
        helga_plugins=[
            'britcoin = helga_britcoin:BritCoinPlugin',
        ],
    ),
)
