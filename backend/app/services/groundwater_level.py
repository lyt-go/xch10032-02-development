"""地下水监测领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class GroundwaterLevelService(BaseModuleService):
    MODULE = "groundwater_level"
    ENTITY = "地下水位"
    OPERATION_TERM = "安排观测"
    ACTION_HOLD = None
    LIST_FIELDS = ["监测井号", "井位坐标", "地下水埋深", "地下水水位", "水温", "监测人", "监测日期", "备注说明"]
    REQUIRED_FIELDS = ["监测井号", "井位坐标", "地下水埋深"]
    STATUS_ORDER = ["待观测", "已观测", "正常", "下降显著", "上升显著"]
    ACTION_RULES = {"安排观测": "已观测", "记录数据": "正常", "标记正常": "下降显著", "显著变化": "上升显著"}
    NEGATIVE_ACTIONS = []
