"""污染事件领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class PollutionEventService(BaseModuleService):
    MODULE = "pollution_event"
    ENTITY = "事件档案"
    OPERATION_TERM = "接报登记"
    ACTION_HOLD = None
    LIST_FIELDS = ["事件编号", "发生河段", "污染物", "污染范围", "处置措施", "记录人", "发生日期", "备注说明"]
    REQUIRED_FIELDS = ["事件编号", "发生河段", "污染物"]
    STATUS_ORDER = ["新发生", "处置中", "已控制", "已消除", "已结案"]
    ACTION_RULES = {"接报登记": "处置中", "开展处置": "已控制", "解除警报": "已消除", "结案归档": "已结案"}
    NEGATIVE_ACTIONS = []
