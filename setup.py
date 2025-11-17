"""
Setup configuration for Power-Consciousness framework
"""

from setuptools import setup, find_packages

setup(
    name="power-consciousness",
    version="1.0.0",
    description="Universal Pattern Space for consciousness modeling",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Power-Consciousness Team",
    packages=find_packages(),
    python_requires=">=3.7",
    install_requires=[
        "pyyaml>=5.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
        ]
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
