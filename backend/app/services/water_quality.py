"""水质监测领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class WaterQualityService(BaseModuleService):
    MODULE = "water_quality"
    ENTITY = "水质数据"
    OPERATION_TERM = "安排采样"
    ACTION_HOLD = None
    LIST_FIELDS = ["采样断面", "采样深度", "水温", "pH值", "溶解氧", "氨氮", "采样人", "备注说明"]
    REQUIRED_FIELDS = ["采样断面", "采样深度", "水温"]
    STATUS_ORDER = ["待采样", "已采样", "已检测", "达标", "超标"]
    ACTION_RULES = {"安排采样": "已采样", "采样完成": "已检测", "检测录入": "达标", "判定结果": "超标"}
    NEGATIVE_ACTIONS = []
