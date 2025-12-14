"""
导入测试脚本
验证所有模块是否可以正确导入
"""
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))

print("=" * 50)
print("测试模块导入")
print("=" * 50)

try:
    print("\n1. 测试config...")
    from app import config
    print("   ✓ config模块导入成功")
    
    print("\n2. 测试models...")
    from app.models import schemas
    print("   ✓ models.schemas导入成功")
    
    print("\n3. 测试API路由...")
    from app.api import chat, articles
    print("   ✓ api.chat导入成功")
    print("   ✓ api.articles导入成功")
    
    print("\n4. 测试utils...")
    from app.utils import article_loader
    print("   ✓ utils.article_loader导入成功")
    
    print("\n5. 测试main...")
    from app import main
    print("   ✓ main模块导入成功")
    
    print("\n" + "=" * 50)
    print("✅ 所有模块导入成功！")
    print("=" * 50)
    
except ImportError as e:
    print(f"\n❌ 导入失败: {e}")
    print("\n请确保：")
    print("1. 已安装所有依赖: pip install -r requirements.txt")
    print("2. 已配置.env文件")
    sys.exit(1)
except Exception as e:
    print(f"\n❌ 错误: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
