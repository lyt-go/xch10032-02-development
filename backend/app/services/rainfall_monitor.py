"""雨量监测领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class RainfallMonitorService(BaseModuleService):
    MODULE = "rainfall_monitor"
    ENTITY = "雨量数据"
    OPERATION_TERM = "采集录入"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联测站", "时段雨量", "日雨量", "降雨历时", "降雨强度", "采集时间", "数据来源", "备注说明"]
    REQUIRED_FIELDS = ["关联测站", "时段雨量", "日雨量"]
    STATUS_ORDER = ["已采集", "小雨", "中雨", "大雨", "暴雨"]
    ACTION_RULES = {"采集录入": "小雨", "等级判定": "中雨", "暴雨标记": "大雨", "数据校核": "暴雨"}
    NEGATIVE_ACTIONS = []
