"""测站登记领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class StationRegisterService(BaseModuleService):
    MODULE = "station_register"
    ENTITY = "测站档案"
    OPERATION_TERM = "登记启用"
    ACTION_HOLD = None
    LIST_FIELDS = ["测站编号", "测站名称", "所在流域", "测站类型", "经纬度", "设站日期", "负责人", "备注说明"]
    REQUIRED_FIELDS = ["测站编号", "测站名称", "所在流域"]
    STATUS_ORDER = ["待启用", "运行中", "维修中", "已停用", "已撤销"]
    ACTION_RULES = {"登记启用": "运行中", "开始运行": "维修中", "报修登记": "已停用", "停止运行": "已撤销"}
    NEGATIVE_ACTIONS = []
