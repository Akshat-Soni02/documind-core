from setuptools import setup, find_packages

setup(
    name="documind_core",
    version="0.1",
    packages=find_packages(),
    install_requires=['google-adk', 'requests', 'setuptools', 'unidiff'],
    python_requires=">=3.9",
)