"""水库运行领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ReservoirOperService(BaseModuleService):
    MODULE = "reservoir_oper"
    ENTITY = "调度档案"
    OPERATION_TERM = "记录参数"
    ACTION_HOLD = None
    LIST_FIELDS = ["水库名称", "库水位", "库容", "入库流量", "出库流量", "记录人", "记录日期", "备注说明"]
    REQUIRED_FIELDS = ["水库名称", "库水位", "库容"]
    STATUS_ORDER = ["正常运行", "调洪运用", "发电运行", "低水位运行"]
    ACTION_RULES = {"记录参数": "正常运行", "调洪调度": "调洪运用", "发电调度": "发电运行", "水位调整": "低水位运行"}
    NEGATIVE_ACTIONS = []
