#!/usr/bin/env python3
"""
定时任务配置验证脚本
用于检查定时任务配置是否正确
"""
import sys
import os
sys.path.insert(0, '/workspace/projects')

def check_config():
    """检查配置文件"""
    print("📋 检查配置文件...")

    config_file = "/workspace/projects/config/scheduled-task.json"
    if not os.path.exists(config_file):
        print(f"❌ 配置文件不存在: {config_file}")
        return False

    print(f"✅ 配置文件存在: {config_file}")

    try:
        import json
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)

        print("\n📄 配置内容：")
        print(f"  任务名称: {config.get('name')}")
        print(f"  Cron表达式: {config.get('schedule', {}).get('cron')}")
        print(f"  时区: {config.get('schedule', {}).get('timezone')}")
        print(f"  执行命令: {config.get('job', {}).get('command')}")
        print(f"  工作目录: {config.get('job', {}).get('working_directory')}")

        return True
    except Exception as e:
        print(f"❌ 读取配置文件失败: {e}")
        return False

def check_script():
    """检查执行脚本"""
    print("\n📄 检查执行脚本...")

    script_file = "/workspace/projects/run_monitor.py"
    if not os.path.exists(script_file):
        print(f"❌ 执行脚本不存在: {script_file}")
        return False

    print(f"✅ 执行脚本存在: {script_file}")

    # 检查是否可执行
    if not os.access(script_file, os.X_OK):
        print(f"⚠️  脚本不可执行，尝试添加执行权限...")
        os.chmod(script_file, 0o755)
        print(f"✅ 已添加执行权限")
    else:
        print(f"✅ 脚本可执行")

    return True

def check_dependencies():
    """检查依赖"""
    print("\n📦 检查依赖...")

    required_packages = [
        ('requests', 'requests'),
        ('beautifulsoup4', 'bs4'),
        ('openpyxl', 'openpyxl'),
        ('coze_coding_dev_sdk', 'coze_coding_dev_sdk')
    ]

    all_ok = True
    for package_name, import_name in required_packages:
        try:
            __import__(import_name)
            print(f"✅ {package_name}")
        except ImportError:
            print(f"❌ {package_name} 未安装")
            all_ok = False

    return all_ok

def check_directories():
    """检查目录"""
    print("\n📁 检查目录...")

    required_dirs = [
        '/workspace/projects/tmp',
        '/workspace/projects/config'
    ]

    all_ok = True
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✅ {dir_path}")
        else:
            print(f"❌ {dir_path} 不存在")
            try:
                os.makedirs(dir_path, exist_ok=True)
                print(f"✅ 已创建: {dir_path}")
            except Exception as e:
                print(f"❌ 创建目录失败: {e}")
                all_ok = False

    return all_ok

def test_run():
    """测试运行"""
    print("\n🚀 测试运行...")

    try:
        import subprocess
        result = subprocess.run(
            ['python3', '/workspace/projects/run_monitor.py'],
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode == 0:
            print("✅ 测试运行成功")
            print("\n📊 执行结果：")
            # 只打印最后20行
            lines = result.stdout.strip().split('\n')
            for line in lines[-20:]:
                print(f"  {line}")
            return True
        else:
            print("❌ 测试运行失败")
            print(f"错误信息: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("❌ 测试运行超时")
        return False
    except Exception as e:
        print(f"❌ 测试运行异常: {e}")
        return False

def main():
    """主函数"""
    print("=" * 80)
    print("🔍 定时任务配置验证")
    print("=" * 80)
    print()

    checks = [
        ("配置文件", check_config),
        ("执行脚本", check_script),
        ("依赖包", check_dependencies),
        ("目录结构", check_directories),
    ]

    results = {}
    for name, check_func in checks:
        results[name] = check_func()

    print("\n" + "=" * 80)
    print("📊 验证结果汇总")
    print("=" * 80)

    for name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{name}: {status}")

    all_passed = all(results.values())

    if all_passed:
        print("\n✅ 所有检查通过！")
        print("\n🎯 下一步：")
        print("  1. 通过平台 UI 配置定时任务")
        print("  2. 或使用配置文件 config/scheduled-task.json")
        print("  3. 启用定时任务")
        print("  4. 等待第二天早上9点自动执行")

        # 询问是否测试运行
        print("\n是否进行测试运行？(y/n): ", end='')
        try:
            choice = input().strip().lower()
            if choice == 'y':
                test_result = test_run()
                if test_result:
                    print("\n✅ 测试运行成功，定时任务配置完成！")
                else:
                    print("\n⚠️  测试运行失败，请检查错误信息")
        except:
            print("\n⚠️  无法进行交互式测试，跳过")

        return 0
    else:
        print("\n❌ 部分检查失败，请修复后重试")
        return 1

if __name__ == "__main__":
    sys.exit(main())
