"""Setup script for framework installation.

This script enables installation of the framework as a Python package
using setuptools, providing backward compatibility with pip.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text() if readme_file.exists() else ""

setup(
    name="enterpriseqa-masterframework",
    version="1.0.0",
    author="QA Engineering Team",
    author_email="qa-lead@example.com",
    description="Enterprise-grade QA automation framework for healthcare, banking, and telecom",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourorg/enterpriseqa-framework",
    packages=find_packages(exclude=["tests*", "docs*"]),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Testing",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.10",
    install_requires=[
        "selenium>=4.16.0",
        "requests>=2.31.0",
        "pytest>=7.4.3",
        "allure-pytest>=2.13.2",
        "pandas>=2.1.4",
        "pyyaml>=6.0.1",
        "faker>=21.0.0",
        "loguru>=0.7.2",
    ],
    extras_require={
        "dev": [
            "black>=23.12.1",
            "pylint>=3.0.3",
            "mypy>=1.8.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "qa-framework=framework.core.test_runner:main",
        ],
    },
)
