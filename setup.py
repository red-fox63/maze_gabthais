from setuptools import setup, find_packages

with open("requirements.txt", "r") as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith("#")]

setup(
    name="maze-gabthais",
    version="0.1.0",
    packages=find_packages(),
    install_requires=requirements,
    python_requires=">=3.8",
    author="Your Name",
    description="A simple Python package with basic functions and calculator",
    long_description=open("README.md").read() if open("README.md", "a").readable() else "",
    long_description_content_type="text/markdown",
)
