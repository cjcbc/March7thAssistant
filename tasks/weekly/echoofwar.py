from datetime import date
import json
import random

from module.config import cfg
from module.overview.plan import echo_day_due
from module.logger import log
from tasks.daily.buildtarget import BuildTarget
from tasks.power.policy import ECHO
from tasks.power.power import Power


class Echoofwar:
    @staticmethod
    def start(*, support=None):
        if not echo_day_due(cfg, date.today()):
            log.info(f"历战余响设为周{cfg.echo_of_war_start_day_of_week}开始，跳过本次")
            return True
        target = BuildTarget.get_target_echo_instance() if cfg.build_target_enable else None
        name = target[1] if target else cfg.instance_names.get(ECHO)
        if name == "随机":
            with open("assets/config/instance_names.json", "r", encoding="utf-8") as f:
                data = json.load(f)
            choices = [key for key in data[ECHO].keys() if key not in ("无", "随机")]
            name = random.choice(choices)
            log.info(f"随机选择历战余响：{name}")
        Power.process(ECHO, name, support=support)
        return True
