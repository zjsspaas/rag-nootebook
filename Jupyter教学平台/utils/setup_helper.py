"""
设置辅助工具
用于在Notebook中快速安装依赖和设置环境
"""

import subprocess
import sys

def install_package(package_name):
    """安装Python包"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        print(f"✅ {package_name} 安装成功")
        return True
    except subprocess.CalledProcessError:
        print(f"❌ {package_name} 安装失败")
        return False

def check_and_install(package_name, import_name=None):
    """检查包是否存在，不存在则安装"""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        print(f"✅ {package_name} 已安装")
        return True
    except ImportError:
        print(f"⚠️ {package_name} 未安装，正在安装...")
        return install_package(package_name)

def setup_basic_environment():
    """设置基础环境"""
    print("=" * 60)
    print("设置基础学习环境")
    print("=" * 60)
    
    basic_packages = [
        ("numpy", "numpy"),
        ("pandas", "pandas"),
        ("torch", "torch"),
        ("transformers", "transformers"),
        ("sentence-transformers", "sentence_transformers"),
        ("langchain", "langchain"),
        ("chromadb", "chromadb"),
    ]
    
    print("\n检查并安装基础包:")
    for package, import_name in basic_packages:
        check_and_install(package, import_name)
    
    print("\n" + "=" * 60)
    print("环境设置完成！")
    print("=" * 60)

if __name__ == "__main__":
    setup_basic_environment()
