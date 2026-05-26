from setuptools import setup, find_packages

with open("requirements.txt") as f:
    install_requires = f.read().strip().split("\n")

setup(
    name="hr_custom_vn",
    version="15.0.0",
    description="Module tùy chỉnh HR cho Việt Nam",
    author="Your Company",
    packages=find_packages(),
    include_package_data=True,
    install_requires=install_requires,
)
