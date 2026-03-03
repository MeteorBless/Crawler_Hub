# -*- coding: utf-8 -*-
"""
【程序入口】
1. 读取 config.py 中的开关配置 (SPIDER_SETTINGS)。
2. 动态加载并实例化开启的爬虫类。
3. 依次执行爬取任务。
"""
import config
from spiders.gm_spider import GuangmingSpider
from spiders.rm_spider import RenminSpider
from spiders.chinanews_spider import ChinaNewsSpider

# 爬虫映射表：配置文件中的键名 -> 对应的爬虫类
SPIDER_MAPPING = {
    "gmw": GuangmingSpider,
    "people": RenminSpider,
    "chinanews": ChinaNewsSpider
}


def main():
    print("=" * 40)
    print("🚀 爬虫调度程序启动")
    print("=" * 40)

    run_count = 0

    # 遍历配置字典
    for spider_name, is_enabled in config.SPIDER_SETTINGS.items():
        # 1. 检查开关是否为 True
        if not is_enabled:
            print(f"⚪ [跳过] {spider_name} (配置为关闭)")
            continue

        # 2. 检查映射表中是否存在该爬虫
        if spider_name not in SPIDER_MAPPING:
            print(f"⚠️ [警告] 配置了未知的爬虫名称 '{spider_name}'，已跳过。")
            continue

        # 3. 实例化并运行
        spider_class = SPIDER_MAPPING[spider_name]
        try:
            print(f"\n▶ 正在运行: {spider_name} ...")
            spider_instance = spider_class()
            spider_instance.run()
            run_count += 1
        except Exception as e:
            print(f"❌ [错误] 爬虫 {spider_name} 发生异常崩溃: {e}")

    print("\n" + "=" * 40)
    if run_count == 0:
        print("⚠️ 没有爬虫被执行，请检查 config.py 中的 SPIDER_SETTINGS。")
    else:
        print(f"✅ 执行结束，共运行了 {run_count} 个爬虫任务。")
    print("=" * 40)


if __name__ == "__main__":
    main()