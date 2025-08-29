from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'multicopter_gazebo_sim'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch/', ['launch/hexacopter_teleop.launch.py']),
        ('share/' + package_name + '/hexacopter/', ['hexacopter/x500.sdf']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/', ['hexacopter/X4_GPS_RGBD/model.config']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/', ['hexacopter/X4_GPS_RGBD/model.sdf']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/materials/textures/', ['hexacopter/X4_GPS_RGBD/materials/textures/led.jpg']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/materials/textures/', ['hexacopter/X4_GPS_RGBD/materials/textures/spotlight.jpg']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/led.dae']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/led_lamp.dae']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/neo11_propeller_cw.dae']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/pelican.dae']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/propeller_ccw.dae']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/propeller_cw.dae']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/spotlight.dae']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/vi_camera.dae']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/vi_sensor.dae']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/x4.dae']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/vi_camera.jpg']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/vi_sensor.jpg']),
        ('share/' + package_name + '/hexacopter/X4_GPS_RGBD/meshes/', ['hexacopter/X4_GPS_RGBD/meshes/x4.jpg']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='shawbicc',
    maintainer_email='faiyazsabik99@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'teleop_node = multicopter_gazebo_sim.teleop_node:main',
            'teleop_keyboard = multicopter_gazebo_sim.teleop_keyboard:main',
        ],
    },
)
