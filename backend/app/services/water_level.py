"""水位监测领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class WaterLevelService(BaseModuleService):
    MODULE = "water_level"
    ENTITY = "水位数据"
    OPERATION_TERM = "采集录入"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联测站", "水位值", "警戒水位", "保证水位", "水势变化", "采集时间", "数据来源", "备注说明"]
    REQUIRED_FIELDS = ["关联测站", "水位值", "警戒水位"]
    STATUS_ORDER = ["已采集", "正常水位", "超警戒", "超保证", "已回落"]
    ACTION_RULES = {"采集录入": "正常水位", "标记正常": "超警戒", "警戒警报": "超保证", "保证警报": "已回落"}
    NEGATIVE_ACTIONS = []
