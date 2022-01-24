from setuptools import setup, find_packages

setup(
	name='url-shortener-service',
	version='0.1.0',
	packages=find_packages(),
	install_requires=[
		'Flask==2.3.2',
		'Click==8.1.3',
		'python-dotenv==1.0.0'
	],
	entry_points={
		'console_scripts': [
			'url-shortener-service=app:main',
		],
	},
)