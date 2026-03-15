from setuptools import find_packages, setup

package_name = 'edhitha_ros'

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
    maintainer='tanmayi_unix',
    maintainer_email='tanmayi_unix@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'edhitha_talker = edhitha_ros.edhitha_talker:main',
            'edhitha_listener = edhitha_ros.edhitha_listener:main',
            'edhitha_service_server = edhitha_ros.edhitha_service_server:main',
            'edhitha_service_client = edhitha_ros.edhitha_service_client:main',
            'edhitha_drone_controller = edhitha_ros.edhitha_drone_controller:main',
   
     ],
    },
)
