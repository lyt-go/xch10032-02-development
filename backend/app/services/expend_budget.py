"""经费预算领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ExpendBudgetService(BaseModuleService):
    MODULE = "expend_budget"
    ENTITY = "预算台账"
    OPERATION_TERM = "编制预算"
    ACTION_HOLD = None
    LIST_FIELDS = ["预算项目", "预算年度", "预算金额", "已执行", "余额", "经办人", "登记日期", "备注说明"]
    REQUIRED_FIELDS = ["预算项目", "预算年度", "预算金额"]
    STATUS_ORDER = ["待审批", "已审批", "执行中", "已结算", "已审计"]
    ACTION_RULES = {"编制预算": "已审批", "审批通过": "执行中", "执行支出": "已结算", "审计确认": "已审计"}
    NEGATIVE_ACTIONS = []
