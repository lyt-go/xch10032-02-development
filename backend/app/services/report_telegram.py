"""报汛电报领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ReportTelegramService(BaseModuleService):
    MODULE = "report_telegram"
    ENTITY = "报汛档案"
    OPERATION_TERM = "拟报登记"
    ACTION_HOLD = None
    LIST_FIELDS = ["发报测站", "发报时间", "水情要素", "流量", "水位", "发报人", "收报确认", "备注说明"]
    REQUIRED_FIELDS = ["发报测站", "发报时间", "水情要素"]
    STATUS_ORDER = ["待发报", "已发报", "已收报", "需重发"]
    ACTION_RULES = {"拟报登记": "已发报", "确认发报": "已收报", "收报确认": "需重发", "重新发报": "待发报"}
    NEGATIVE_ACTIONS = []
