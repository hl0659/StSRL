from setuptools import setup, find_packages

setup(
    name="stsrl",
    version="0.1.0",
    description="Gymnasium-compatible RL environment for Slay the Spire",
    author="hl0659",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "gymnasium",
        "stable-baselines3",
        "torch",
        "numpy",
    ],
    extras_require={
        "dev": ["pytest"],
    },
)
