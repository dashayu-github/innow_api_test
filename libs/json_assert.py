# libs/json_assert.py
# -*- coding: utf-8 -*-

import re
from typing import Any, Dict, List


class JsonAssert:
    """
    JSON 断言工具

    设计原则：
    1. 单值路径 → 单值断言
    2. 多值路径（[*]）→ 列表断言
    3. 成功不返回值，失败抛 AssertionError
    4. NOT 规则 = 只要命中一个就失败
    """

    # =========================
    # 主入口
    # =========================
    @classmethod
    def assert_json(cls, resp: Dict, rules: Dict):
        """
        resp: 接口返回 JSON（dict）
        rules: 断言规则
        """
        for path, rule in rules.items():
            value = cls._extract_value(resp, path)

            # ★ 用 path 判断是否多值，而不是 value 类型
            if "[*]" in path:
                cls._assert_multi(value, rule, path)
            else:
                cls._assert_single(value, rule, path)

        # 成功 = 无返回值
        return

    # =========================
    # 多值断言（列表）
    # =========================
    @classmethod
    def _assert_multi(cls, values: List, rule: Any, path: str):
        """
        values: list
        rule: 断言规则
        """

        # ---------- NOT ----------
        if isinstance(rule, str) and rule.startswith("not:"):
            sub_rule = rule[4:]
            cls._assert_not(values, sub_rule, path)
            return

        # ---------- ANY（默认） ----------
        for v in values:
            try:
                cls._assert_single(v, rule, path)
                return  # 任意一个满足即可
            except AssertionError:
                continue

        raise AssertionError(
            f"❌ {path} 所有元素均不满足规则 {rule}，实际值={values}"
        )

    # =========================
    # NOT 规则（多值）
    # =========================
    @classmethod
    def _assert_not(cls, values: List, sub_rule: str, path: str):
        """
        NOT 语义：
        只要有一个元素命中 sub_rule → 失败
        """
        hit = []

        for v in values:
            try:
                cls._assert_single(v, sub_rule, path)
                hit.append(v)
            except AssertionError:
                pass

        if hit:
            raise AssertionError(
                f"❌ {path} NOT 规则失败，命中值={hit}，规则={sub_rule}"
            )

    # =========================
    # 单值断言
    # =========================
    @classmethod
    def _assert_single(cls, actual: Any, rule: Any, path: str):
        """
        对单个值执行断言
        """

        # ---------- 直接等于 ----------
        if not isinstance(rule, str):
            if actual != rule:
                raise AssertionError(
                    f"❌ {path} 断言失败，期望={rule}，实际={actual}"
                )
            return

        # ---------- contains ----------
        if rule.startswith("contains:"):
            expected = rule.split(":", 1)[1]
            if expected not in str(actual):
                raise AssertionError(
                    f"❌ {path} 不包含 {expected}，实际值={actual}"
                )
            return

        # ---------- regex ----------
        if rule.startswith("regex:"):
            pattern = rule.split(":", 1)[1]
            if not re.search(pattern, str(actual)):
                raise AssertionError(
                    f"❌ {path} 不匹配正则 {pattern}，实际值={actual}"
                )
            return

        # ---------- len ----------
        if rule.startswith("len:"):
            cls._assert_len(actual, rule, path)
            return

        # ---------- 精确字符串 ----------
        if str(actual) != rule:
            raise AssertionError(
                f"❌ {path} 断言失败，期望={rule}，实际={actual}"
            )

    # =========================
    # len 规则
    # =========================
    @classmethod
    def _assert_len(cls, actual: Any, rule: str, path: str):
        """
        支持：
        len:>3
        len:>=1
        len:==5
        """
        if not hasattr(actual, "__len__"):
            raise AssertionError(f"❌ {path} 不支持 len 判断")

        m = re.match(r"len:(>=|<=|==|>|<)(\d+)", rule)
        if not m:
            raise AssertionError(f"❌ len 规则格式错误: {rule}")

        op, num = m.groups()
        num = int(num)
        actual_len = len(actual)

        compare = {
            ">": actual_len > num,
            ">=": actual_len >= num,
            "<": actual_len < num,
            "<=": actual_len <= num,
            "==": actual_len == num,
        }

        if not compare[op]:
            raise AssertionError(
                f"❌ {path} 长度断言失败，len={actual_len}，规则={rule}"
            )

    # =========================
    # JSON Path 提取（核心）
    # =========================
    @classmethod
    def _extract_value(cls, data: Any, path: str):
        """
        规则：
        - 普通路径 → 返回单值
        - 带 [*] → 返回 list
        """
        parts = path.replace("]", "").split(".")
        current = [data]
        is_multi = False

        for part in parts:
            next_level = []

            if part.endswith("[*"):
                is_multi = True
                key = part[:-2]
                for item in current:
                    if isinstance(item, dict):
                        next_level.extend(item.get(key, []))
            else:
                for item in current:
                    if isinstance(item, dict) and part in item:
                        next_level.append(item[part])

            current = next_level

        if is_multi:
            return current
        return current[0] if current else None

# res={"status":"200","data":[{"id":"91337092205907968","name":"美国","code":"USA"},{"id":"96334054554603520","name":"台湾","code":"TWN"},{"id":"96334126986039296","name":"韩国","code":"KOR"},{"id":"101329168470761472","name":"墨西哥","code":"MEX"},{"id":"101470738024140800","name":"日本","code":"JPN"},{"id":"106545529736736768","name":"菲律宾","code":"PHL"},{"id":"106547272535248896","name":"越南","code":"VNM"},{"id":"107549216068673536","name":"沙特阿拉伯","code":"SAU"},{"id":"109399646071824384","name":"新加坡","code":"SGP"},{"id":"129286983802736640","name":"德国","code":"DEU"},{"id":"129289049795252224","name":"其他","code":"OTHER"},{"id":"132506962462191616","name":"阿尔及利亚","code":"DZA"},{"id":"135405737830334464","name":"泰国","code":"THA"},{"id":"149142074533580800","name":"安圭拉","code":"AIA"}]}
#
# JsonAssert.assert_json(res,  {
#     "status":"200",
#     "data[*].name":"not:contains:美国"
# })
