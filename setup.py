from setuptools import find_packages, setup
from typing import List

#Constant for the editable install trigger
HYPEN_EDITABLE = '-e .'

def get_requirements(file_path: str) -> List[str]:
    '''
    This function will return the list of requirements from the requirements.txt file
    It cleans newline characters and ignores comments and empty lines, and handles editable installs.
    '''
    with open(file_path, 'r') as file:
        #Read all lines
        lines = file.readlines()

        #Use strip() to clean newline characters and spaces
        #Filter out comments and empty lines
        requirements = [req.strip() for req in lines if req.strip() and not req.startswith('#')]

        #Remove '-e .' if present, as it is not a package name , but a pip install trigger
        if HYPEN_EDITABLE in requirements:
            requirements.remove(HYPEN_EDITABLE)

    return requirements

setup(
    name='mlproject',
    version='0.0.1',
    author='Rahul Ninawe',
    author_email='rahulninawe4@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)