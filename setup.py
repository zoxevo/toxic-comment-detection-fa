from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="toxic-comment-detection-fa",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="تشخیص دیدگاه‌های سمی در متون فارسی با استفاده از یادگیری عمیق",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.9",
    install_requires=[
        # وابستگی‌ها رو از requirements.txt می‌خونیم، اما اینجا هم می‌ذاریم برای سازگاری
        "pandas>=2.0",
        "torch>=2.0",
        "transformers>=4.30",
        "scikit-learn>=1.3",
        "tqdm",
        "pyyaml",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    entry_points={
        "console_scripts": [
            # بعداً اسکریپت‌های اجرایی رو اضافه می‌کنیم
        ],
    },
)