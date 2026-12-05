#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Path helper adapted for the portable Windows capture executable."""
import os
import sys
from helper.FileHelper import FileHelper


class ProjectHelper(object):
    def __init__(self):
        self._code_entrance_path = self._get_project_path()
        self._resource_path = os.path.abspath(
            os.environ.get("SHEEP_CAPTURE_RESOURCE_DIR", self._code_entrance_path)
        )
        self._project_directory_path = self._init_project_directory_path()
        self._project_file_path = self._init_project_file_path()
        self._project_config = self._init_project_config()

    def _init_project_directory_path(self):
        result_dict = {
            "static_map": os.path.join(self._code_entrance_path, "static", "map")
        }
        os.makedirs(result_dict["static_map"], exist_ok=True)
        return result_dict

    def _init_project_file_path(self):
        return {
            "config": os.path.join(self._resource_path, "config.json"),
            "online_data": os.path.join(self._code_entrance_path, "online_data.json"),
            "block_info": os.path.join(self._resource_path, "static", "skin", "block_info.json"),
            "skin_info": os.path.join(self._resource_path, "static", "skin", "skin_info.json"),
            "topic_info": os.path.join(self._resource_path, "static", "skin", "topic_info.json"),
        }

    def _init_project_config(self):
        return FileHelper().read_json_data(self._project_file_path["config"])

    def get_project_config(self):
        return self._project_config

    def get_project_directory_path(self, key):
        return self._project_directory_path.get(key)

    def get_project_file_path(self, key):
        return self._project_file_path.get(key)

    def get_unique_online_data(self, unique_name, game_type):
        return os.path.join(self._code_entrance_path, "{}_{}.json".format(unique_name, game_type))

    def _get_project_path(self):
        configured = os.environ.get("SHEEP_CAPTURE_DATA_DIR")
        if configured:
            path = os.path.abspath(configured)
            os.makedirs(path, exist_ok=True)
            return path

        if os.path.basename(os.path.abspath(sys.argv[0])).lower() == "solve.py":
            return os.path.dirname(os.path.abspath(sys.argv[0]))
        for index, item in enumerate(sys.argv[:-1]):
            if item in ("-s", "--script"):
                return os.path.dirname(os.path.abspath(sys.argv[index + 1]))
        return os.path.dirname(os.path.abspath(__file__))
