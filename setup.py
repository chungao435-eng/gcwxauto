from setuptools import setup, find_packages

setup(
    name="gcwxauto",  # 从 pyproject.toml 中提取
    version="39.2.1",  # 从 pyproject.toml 中提取
    packages=find_packages(),  # 自动发现所有包
    install_requires=[  # 从 pyproject.toml 中提取
        "tenacity",
    "pywin32",
    "pyperclip",
    "pillow",
    "psutil",
    "colorama",
    "comtypes"
    ],
    author="Cluic",  # 从 pyproject.toml 中提取
    author_email="tikic@qq.com",  # 从 pyproject.toml 中提取
    description="wxauto 3.9 archive version",  # 从 pyproject.toml 中提取
    long_description=open("README.md").read(),  # 长描述（通常从 README.md 中读取）
    long_description_content_type="text/markdown",  # README 文件的格式
    url="https://github.com/your_username/your_project",  # 填写你 GitHub 上的项目链接
    classifiers=[  # 分类信息
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8,<=3.15",  # 从 pyproject.toml 中提取
)
