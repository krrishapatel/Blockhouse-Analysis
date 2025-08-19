#!/usr/bin/env python3
"""
Setup script for Blockhouse Order Book Analysis Project
"""

from setuptools import setup, find_packages

# Read the README file
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="blockhouse-analysis",
    version="1.0.0",
    author="Krrisha Patel",
    author_email="",  # Add your email if you want
    description="Advanced quantitative finance analysis of market impact functions and optimal execution strategies",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="",  # Add your GitHub repo URL when you create it
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Financial and Insurance Industry",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Office/Business :: Financial :: Investment",
        "Topic :: Scientific/Engineering :: Mathematics",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "jupyter>=1.0.0",
            "ipykernel>=6.0.0",
            "pytest>=6.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
        ],
        "optional": [
            "numba>=0.56.0",
            "cython>=0.29.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "blockhouse-demo=demo:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.png", "*.md", "*.txt"],
    },
    keywords="quantitative finance, market impact, optimal execution, order book analysis, trading algorithms",
    project_urls={
        "Bug Reports": "",  # Add when you have a repo
        "Source": "",       # Add when you have a repo
        "Documentation": "", # Add when you have a repo
    },
)
