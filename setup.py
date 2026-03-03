from os import path

from setuptools import setup

this_directory = path.abspath(path.dirname(__file__))
with open(path.join(this_directory, "README.md"), encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="cbpi4-ChartResetStep",
    version="0.0.1",
    description="CraftBeerPi4 chart reset mash step plugin",
    author="Local Dev",
    author_email="dev@example.com",
    url="https://example.com/cbpi4-ChartResetStep",
    include_package_data=True,
    package_data={
        "": ["*.txt", "*.rst", "*.yaml"],
        "cbpi4-ChartResetStep": ["*", "*.txt", "*.rst", "*.yaml"],
    },
    packages=["cbpi4-ChartResetStep"],
    long_description=long_description,
    long_description_content_type="text/markdown",
)
