from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'drone_delivery'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'description'), glob('description/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='yacine',
    maintainer_email='yacineikni10@gmail.com',
    description='Autonomous Drone Delivery Project for High-Value Bundles',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={'console_scripts': []},
)

