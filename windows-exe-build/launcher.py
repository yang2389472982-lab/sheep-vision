# -*- coding: utf-8 -*-
"""Portable launcher for the SheepSolver safe capture addon."""
from __future__ import annotations
import os
import sys
from pathlib import Path


def get_resource_dir() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS).resolve()
    return Path(__file__).resolve().parent


def get_data_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def main() -> int:
    args = sys.argv[1:]
    if "--help" in args or "-h" in args:
        print("SheepCapture.exe [--phone] [--self-test]\n")
        print("默认：仅监听本机 127.0.0.1:6666（电脑微信）")
        print("--phone：监听 0.0.0.0:6666，允许同一局域网内的手机连接")
        print("--self-test：仅检查打包资源，不启动代理")
        return 0

    resource_dir = get_resource_dir()
    data_dir = get_data_dir()
    os.environ["SHEEP_CAPTURE_RESOURCE_DIR"] = str(resource_dir)
    os.environ["SHEEP_CAPTURE_DATA_DIR"] = str(data_dir)
    os.chdir(data_dir)
    sys.path.insert(0, str(resource_dir))

    required = [resource_dir / "capture_safe.py", resource_dir / "config.json",
                resource_dir / "core", resource_dir / "helper"]
    missing = [str(p) for p in required if not p.exists()]
    if missing:
        print("[错误] 程序资源缺失：" + ", ".join(missing))
        input("按回车退出...")
        return 2

    if "--self-test" in args:
        try:
            import mitmproxy  # noqa: F401
            from helper.ProjectHelper import ProjectHelper
            from core.map.StaticDataGenerator import StaticDataGenerator  # noqa: F401
            helper = ProjectHelper()
            print("[通过] mitmproxy、地图解析模块和配置文件均可加载。")
            print("[通过] 地图缓存目录：{}".format(helper.get_project_directory_path("static_map")))
            print("[通过] online_data.json 输出位置：{}".format(helper.get_project_file_path("online_data")))
            return 0
        except Exception as exc:
            print("[失败] 自检未通过：{}".format(type(exc).__name__))
            return 3

    phone_mode = "--phone" in args
    listen_host = "0.0.0.0" if phone_mode else "127.0.0.1"
    listen_port = "6666"
    addon = str(resource_dir / "capture_safe.py")

    print("=" * 58)
    print("SheepCapture · Windows 免 Python 安全捕获版")
    print("监听地址：{}:{}".format(listen_host, listen_port))
    print("过滤目标：cat-match.easygame2021.com")
    print("不会读取、打印或保存请求头、Cookie 或游戏 Token。")
    print("按 Ctrl+C 停止。停止后请关闭系统代理并撤销不再需要的证书信任。")
    if phone_mode:
        print("手机模式：手机与电脑需处于同一可信 Wi-Fi；电脑防火墙可能询问是否允许访问。")
    else:
        print("本机模式：将 Windows 手动代理设为 127.0.0.1，端口 6666。")
    print("地图文件将写入：{}".format(data_dir / "online_data.json"))
    print("=" * 58)

    sys.argv = [
        "mitmdump",
        "--listen-host", listen_host,
        "--listen-port", listen_port,
        "--allow-hosts", r"^cat-match\.easygame2021\.com$",
        "-s", addon,
    ]
    try:
        from mitmproxy.tools.main import mitmdump
        mitmdump()
        return 0
    except KeyboardInterrupt:
        print("\n[SheepCapture] 已停止。")
        return 0
    except SystemExit as exc:
        return int(exc.code or 0)
    except Exception as exc:
        print("\n[SheepCapture] 启动失败：{}".format(type(exc).__name__))
        print("请把错误信息发回来排查，不要发送 Token、Cookie 或抓包内容。")
        input("按回车退出...")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
