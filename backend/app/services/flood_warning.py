"""洪水预警领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class FloodWarningService(BaseModuleService):
    MODULE = "flood_warning"
    ENTITY = "预警信息"
    OPERATION_TERM = "分析研判"
    ACTION_HOLD = None
    LIST_FIELDS = ["预警编号", "影响流域", "预警等级", "洪峰流量", "洪峰水位", "发布人", "发布时间", "备注说明"]
    REQUIRED_FIELDS = ["预警编号", "影响流域", "预警等级"]
    STATUS_ORDER = ["待研判", "已研判", "已发布", "已解除", "已升级"]
    ACTION_RULES = {"分析研判": "已研判", "发布预警": "已发布", "解除预警": "已解除", "升级预警": "已升级"}
    NEGATIVE_ACTIONS = []
