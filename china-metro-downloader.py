import requests
import os
from itertools import product
import time


def download_metro_map():
    """
    自动生成城市拼音缩写并尝试下载地铁线路图
    """
    # 创建保存图片的文件夹
    save_dir = "metro_maps2"
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    # 网站基础URL格式
    base_url = "https://www.metroman.cn/assets/img/metro/map/routemap_{}_cn.png"

    # 小写字母表
    letters = 'abcdefghijklmnopqrstuvwxyz'

    # 成功下载的计数器
    success_count = 0
    failed_count = 0

    # 设置请求头，模拟浏览器访问
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    # 设置请求超时时间（秒）
    timeout = 10

    # 从1位到4位字母进行尝试
    for length in range(1, 5):
        print(f"正在尝试 {length} 位字母组合...")

        # 生成所有可能的组合
        combinations = product(letters, repeat=length)

        for combo in combinations:
            # 将元组转换为字符串
            city_code = ''.join(combo)
            url = base_url.format(city_code)

            # 构造保存的文件名
            filename = f"metro_{city_code}.png"
            filepath = os.path.join(save_dir, filename)

            try:
                # 发送GET请求
                response = requests.get(url, headers=headers, timeout=timeout, stream=True)

                # 检查响应状态码和内容类型
                if response.status_code == 200 and 'image' in response.headers.get('Content-Type', ''):
                    # 保存图片
                    with open(filepath, 'wb') as f:
                        for chunk in response.iter_content(chunk_size=8192):
                            f.write(chunk)

                    print(f"✓ 成功下载: {city_code} (保存为 {filename})")
                    success_count += 1

                    # 成功下载后稍作延迟，避免请求过快
                    time.sleep(0.1)
                else:
                    failed_count += 1

                    # 显示失败的尝试（可选，会输出很多）
                    # print(f"✗ 失败: {city_code} (状态码: {response.status_code})")

            except requests.exceptions.RequestException as e:
                failed_count += 1
                # 不显示所有错误，避免输出过多
                pass

            # 显示进度（每尝试1000次显示一次）
            if (success_count + failed_count) % 1000 == 0:
                print(f"进度: 已尝试 {success_count + failed_count} 个组合，成功 {success_count} 个")

        print(f"完成 {length} 位字母组合的尝试")

    print(f"\n{'=' * 50}")
    print(f"下载完成!")
    print(f"成功下载: {success_count} 张图片")
    print(f"失败尝试: {failed_count} 次")
    print(f"图片保存到: {os.path.abspath(save_dir)}")
    print(f"{'=' * 50}")


# 更高效的版本：只尝试已知的城市拼音缩写
def download_known_cities():
    """
    只尝试已知的中国地铁城市拼音缩写
    """
    # 已知的中国地铁城市拼音缩写列表（基于常见城市）
    known_cities = [
        'bj', 'sh', 'gz', 'sz', 'cd', 'cq', 'tj', 'nj', 'wh', 'xa',
        'hz', 'zz', 'suz', 'sy', 'cc', 'dl', 'km', 'nb', 'wx', 'cs',
        'nn', 'hf', 'qd', 'nc', 'fz', 'xm', 'heb', 'jn', 'lz', 'gy',
        'sjz', 'hu', 'ty', 'wlmq', 'cz', 'xz', 'sx', 'ly', 'wuh', 'fs',
        'dg', 'wz', 'dg', 'fs', 'zh', 'zs', 'hz', 'jx', 'jy', 'zs'
    ]

    # 去重
    known_cities = list(set(known_cities))

    # 创建保存图片的文件夹
    save_dir = "metro_maps_known"
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    # 网站基础URL格式
    base_url = "https://www.metroman.cn/assets/img/metro/map/routemap_{}_cn.png"

    # 设置请求头
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    success_count = 0

    print(f"正在尝试 {len(known_cities)} 个已知城市缩写...")

    for city_code in known_cities:
        url = base_url.format(city_code)
        filename = f"metro_{city_code}.png"
        filepath = os.path.join(save_dir, filename)

        try:
            response = requests.get(url, headers=headers, timeout=10, stream=True)

            if response.status_code == 200 and 'image' in response.headers.get('Content-Type', ''):
                with open(filepath, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)

                print(f"✓ 成功下载: {city_code}")
                success_count += 1
            else:
                print(f"✗ 未找到: {city_code}")

        except requests.exceptions.RequestException as e:
            print(f"✗ 请求失败: {city_code} ({str(e)})")

        # 避免请求过快
        time.sleep(0.2)

    print(f"\n下载完成! 成功下载 {success_count}/{len(known_cities)} 张图片")
    return success_count


# 优化版本：使用多线程加速（可选）
def download_with_threads():
    """
    使用多线程加速下载已知城市
    注意：请谨慎使用，避免对目标服务器造成过大压力
    """
    import concurrent.futures

    known_cities = [
        'bj', 'sh', 'gz', 'sz', 'cd', 'cq', 'tj', 'nj', 'wh', 'xa',
        'hz', 'zz', 'suz', 'sy', 'cc', 'dl', 'km', 'nb', 'wx', 'cs',
        'nn', 'hf', 'qd', 'nc', 'fz', 'xm', 'heb', 'jn', 'lz', 'gy',
        'sjz', 'hu', 'ty', 'wlmq', 'cz', 'xz', 'sx', 'ly', 'wuh', 'fs',
        'dg', 'wz', 'zh'
    ]

    save_dir = "metro_maps_threaded"
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    base_url = "https://www.metroman.cn/assets/img/metro/map/routemap_{}_cn.png"

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    def download_single(city_code):
        url = base_url.format(city_code)
        filename = f"metro_{city_code}.png"
        filepath = os.path.join(save_dir, filename)

        try:
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200 and 'image' in response.headers.get('Content-Type', ''):
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                return city_code, True
            else:
                return city_code, False
        except:
            return city_code, False

    print(f"使用多线程下载 {len(known_cities)} 个城市...")
    success_count = 0

    # 使用线程池，限制并发数为5，避免对服务器造成过大压力
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = {executor.submit(download_single, city): city for city in known_cities}

        for future in concurrent.futures.as_completed(futures):
            city_code, success = future.result()
            if success:
                print(f"✓ 成功下载: {city_code}")
                success_count += 1
            else:
                print(f"✗ 失败: {city_code}")

    print(f"\n下载完成! 成功下载 {success_count}/{len(known_cities)} 张图片")
    return success_count


if __name__ == "__main__":
    print("中国地铁线路图下载工具")
    print("=" * 50)
    print("请选择下载模式:")
    print("1. 暴力破解模式（尝试所有1-4位字母组合，非常耗时）")
    print("2. 已知城市模式（只尝试常见城市缩写，推荐）")
    print("3. 多线程已知城市模式（速度更快）")

    choice = input("请选择 (1/2/3): ").strip()

    if choice == "1":
        print("警告: 暴力破解模式将尝试 26^1+26^2+26^3+26^4 = 475,254 种组合!")
        print("这可能需要很长时间，并且可能会对目标服务器造成压力。")
        confirm = input("确定要继续吗? (y/n): ").strip().lower()
        if confirm == 'y':
            download_metro_map()
        else:
            print("已取消")
    elif choice == "2":
        download_known_cities()
    elif choice == "3":
        download_with_threads()
    else:
        print("无效选择，默认使用已知城市模式")
        download_known_cities()
