# =========================================================
# radar_iface.py — UI 与底层 UART 之间的专用接口层
# main.py 只依赖本文件，不直接访问 UART_2 内部字典结构。
# 后期新增字段：在 VitalsSnapshot 加属性 + 在 get_vitals() 里赋值即可。
# =========================================================

from dataclasses import dataclass, field
from typing import List

import UART_2

# =========================================================
# 文本映射 — UI 层通过本文件统一访问，不直接引用 UART_2 常量
# =========================================================
EXIST_TEXT       = UART_2.HUMAN_EXIST_TEXT    # {0: "无人", 1: "有人"}
MOTION_TEXT      = UART_2.MOVE_STATE_TEXT     # {0: "无人", 1: "静止", 2: "活跃"}
BREATH_STATE_TEXT = UART_2.BREATH_STATE_TEXT  # {1:"正常", 2:"呼吸过高", 3:"呼吸过低", 4:"无呼吸"}
BED_TEXT         = UART_2.BED_STATE_TEXT      # {0:"离床", 1:"入床", 2:"无"}
SLEEP_STATE_TEXT = UART_2.SLEEP_STATE_TEXT    # {0:"深睡", 1:"浅睡", 2:"清醒", 3:"无人"}


# =========================================================
# 数据结构 — UI 层所需字段，全部有类型与默认值
# 新增字段：在此处追加属性，再在 get_vitals() 里从 snapshot 赋值
# =========================================================
@dataclass
class VitalsSnapshot:
    # ---------- 人体存在 ----------
    exist: int = 0          # 0=无人  1=有人
    motion_val: int = 0     # 体动强度 0~100
    motion_state: int = 0   # 0=无人  1=静止  2=活跃

    # ---------- 心率 ----------
    heart_rate: int = 0                          # bpm
    heart_wave: List[int] = field(default_factory=list)

    # ---------- 呼吸 ----------
    breath_rate: int = 0                         # 次/min
    breath_state: int = 0                        # 1=正常 2=过高 3=过低 4=无呼吸
    breath_wave: List[int] = field(default_factory=list)

    # ---------- 睡眠 / 在床 ----------
    bed: int = 0            # 0=离床  1=入床  2=无
    sleep_state: int = 3    # 0=深睡  1=浅睡  2=清醒  3=无人

    # ---------- 系统诊断 ----------
    frame_count: int = 0
    parse_error_count: int = 0
    checksum_error_count: int = 0


# =========================================================
# 核心接口函数
# =========================================================
def get_vitals() -> VitalsSnapshot:
    """返回当前雷达数据快照，UI 层唯一的数据入口。"""
    snap, _ = UART_2.get_snapshot()
    heart_rate = snap["heart"]["rate"]
    breath_rate = snap["breath"]["rate"]
    vital_active = heart_rate > 0 or breath_rate > 0

    # UI 展示兜底：部分雷达固件会先持续上报心率/呼吸，但人体存在/在床状态延迟或仍为无人。
    # 原始数据仍保留在 UART_2 中；这里仅避免监护屏出现“有生命体征但显示无人”的演示冲突。
    display_exist = snap["human"]["exist"]
    display_motion_state = snap["human"]["motion_state"]
    display_bed = snap["sleep"]["bed"]
    display_sleep_state = snap["sleep"]["state"]
    if vital_active and display_exist == 0:
        display_exist = 1
        display_bed = 1
        display_sleep_state = 2
        if display_motion_state == 0:
            display_motion_state = 1

    return VitalsSnapshot(
        exist                = display_exist,
        motion_val           = snap["human"]["motion_val"],
        motion_state         = display_motion_state,
        heart_rate           = heart_rate,
        heart_wave           = snap["heart"]["wave"],
        breath_rate          = breath_rate,
        breath_state         = snap["breath"]["state"],
        breath_wave          = snap["breath"]["wave"],
        bed                  = display_bed,
        sleep_state          = display_sleep_state,
        frame_count          = snap["system"]["frame_count"],
        parse_error_count    = snap["system"]["parse_error_count"],
        checksum_error_count = snap["system"]["checksum_error_count"],
    )


def start() -> None:
    """启动串口采集、API 服务及所有后台线程。由 main.py 在后台线程调用。"""
    UART_2.start()


_start_error: str = ""


def start_safe() -> None:
    """启动串口，失败时将错误信息写入 _start_error 供 UI 查询。"""
    global _start_error
    try:
        UART_2.start()
    except Exception as e:
        _start_error = str(e)
        print("雷达启动失败:", e)


def get_start_error() -> str:
    """返回启动错误信息，正常则返回空字符串。"""
    return _start_error
