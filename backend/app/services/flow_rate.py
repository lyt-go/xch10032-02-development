"""流量监测领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class FlowRateService(BaseModuleService):
    MODULE = "flow_rate"
    ENTITY = "流量数据"
    OPERATION_TERM = "施测登记"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联测站", "流量值", "流速", "断面面积", "测验方法", "测验人", "测验日期", "备注说明"]
    REQUIRED_FIELDS = ["关联测站", "流量值", "流速"]
    STATUS_ORDER = ["待施测", "已施测", "已校核", "需重测"]
    ACTION_RULES = {"施测登记": "已施测", "录入数据": "已校核", "校核确认": "需重测", "申请重测": "待施测"}
    NEGATIVE_ACTIONS = []
