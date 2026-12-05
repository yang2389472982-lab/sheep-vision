#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Safe-output capture addon for SheepSolver 1.1.0.

Only handles game-start response bodies for the configured game host.
It never reads, prints, or saves request headers, Cookie, or game tokens.
"""
import json
import urllib.parse

from core.map.OnlineDataAnalyzer import OnlineDataAnalyzer
from core.map.StaticDataGenerator import StaticDataGenerator
from helper.ProjectHelper import ProjectHelper


class DataAnalyzer:
    def __init__(self):
        self._project_helper = ProjectHelper()
        config = self._project_helper.get_project_config()["link"]
        self._game_start_list = [item["start"] for item in config["game"].values()]
        self._static_map_link = "{}/{}".format(
            config["domain"]["static"], config["other"]["static_map"]
        )
        self._static_map_path = self._project_helper.get_project_directory_path("static_map")
        self._online_data_analyzer = OnlineDataAnalyzer(
            self._static_map_path, self._static_map_link
        )
        self._static_data_generator = StaticDataGenerator(self._static_map_path)

    def response(self, flow):
        try:
            if flow.response is None:
                return
            parsed = urllib.parse.urlparse(flow.request.pretty_url)
            if parsed.netloc != "cat-match.easygame2021.com":
                return
            if not any(path_item in parsed.path for path_item in self._game_start_list):
                return

            response_data = json.loads(flow.response.get_text(strict=False))
            if response_data.get("err_code") != 0:
                print("[SheepSolver] 游戏响应未成功，未生成地图文件。")
                return

            self._online_data_analyzer.download_map_struct_data(response_data)
            save_path = self._project_helper.get_project_file_path("online_data")
            self._static_data_generator.generate_final_map_file(response_data, save_path)
            print("[SheepSolver] 已处理游戏地图响应；请检查 online_data.json。")
        except Exception as exc:
            print("[SheepSolver] 地图处理失败：{}".format(type(exc).__name__))


addons = [DataAnalyzer()]
