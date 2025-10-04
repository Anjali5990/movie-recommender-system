from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

AUTHOR_NAME = 'ANJALI'
SRC_REPO = 'src'
LIST_OF_REQUIREMENTS = ['streamlit']  # fixed typo

setup(
    name=SRC_REPO,   # Name of your package
    version='0.0.1', # Version number (first release)
    author=AUTHOR_NAME,
    author_email='anjalithakur2997@gmail.com',
    description='A small example package for movies recommendation',
    long_description=long_description,
    long_description_content_type='text/markdown',
    packages=find_packages(where=SRC_REPO),  # Correct way to include packages
    package_dir={'': SRC_REPO},              # Tells setuptools that code is in "src/"
    python_requires='>=3.7',
    install_requires=LIST_OF_REQUIREMENTS,
)
