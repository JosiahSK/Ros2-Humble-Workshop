from setuptools import find_packages, setup

package_name = 'my_beginner_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        # Required for ament index registration
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        # Include package.xml in the share directory
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='your@email.com',
    description='A beginner-friendly ROS 2 Python package for learning',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            # Format: 'executable_name = package_name.module_name:function_name'
            #
            # After building, run with:
            #   ros2 run my_beginner_pkg <executable_name>
            'minimal_node = my_beginner_pkg.minimal_node:main',
            'simple_publisher = my_beginner_pkg.simple_publisher:main',
            'simple_subscriber = my_beginner_pkg.simple_subscriber:main',
            'turtle_controller = my_beginner_pkg.turtle_controller:main',
        ],
    },
)
