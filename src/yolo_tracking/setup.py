from setuptools import find_packages, setup

package_name = 'yolo_tracking'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='pes1ug23cs127',
    maintainer_email='pes1ug23cs127@todo.todo',
    description='YOLO Object Tracking with Distance Estimation',
    license='Apache License 2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'yolo_node = yolo_tracking.yolo_node:main',
        ],
    },
)
