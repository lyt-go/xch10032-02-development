"""水资源公报领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class WaterResourceService(BaseModuleService):
    MODULE = "water_resource"
    ENTITY = "公报档案"
    OPERATION_TERM = "开始编制"
    ACTION_HOLD = None
    LIST_FIELDS = ["公报年份", "公报范围", "水资源量", "用水量", "水质状况", "编制人", "编制日期", "备注说明"]
    REQUIRED_FIELDS = ["公报年份", "公报范围", "水资源量"]
    STATUS_ORDER = ["编制中", "已编制", "已审核", "已发布", "已存档"]
    ACTION_RULES = {"开始编制": "已编制", "完成编制": "已审核", "审核发布": "已发布", "存档备案": "已存档"}
    NEGATIVE_ACTIONS = []
