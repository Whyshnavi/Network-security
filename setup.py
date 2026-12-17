from setuptools import setup, find_packages
from typing import List

def get_requirements() -> List[str]:
    """Read requirements from a file and return them as a list."""
    
    requirement_lst:List[str] = []
    try:
        with open('requirements.txt','r') as file:
            lines=file.readlines()
            for line in lines:
                requirement=line.strip()
                if requirement and requirement!= '-e .':
                    requirement_lst.append(requirement)

    except FileNotFoundError:
        print(f"Error: The file was not found.")


    return requirement_lst

setup(
    name='Network-security',
    version='0.0.1',
    author= 'WHYSHNAVI',
    author_email='whyshnavi01@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements(),
)