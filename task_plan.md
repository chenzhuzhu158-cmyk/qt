# 当前任务梳理

## 目标
把当前 `E:\专业\比赛\大三下嵌入式\qt` 项目整理成可继续推进的任务清单，明确现状、边界、风险和下一步验证标准。

## CoT: 问题定义

### 核心问题
- 原始需求：梳理当前任务。
- 问题本质：确认这个 Python Qt 雷达生命体征监测原型目前处于什么状态，以及后续最应该推进哪些工程任务。
- 成功标准：能清楚说明项目结构、已知风险、优先级和可验证的下一步。

### 约束与边界
- 硬约束：不改动业务代码；只做任务整理和静态检查。
- 软约束：保持规划轻量，避免过度设计。
- 边界：当前只覆盖本目录中的 Python/PySide6 代码，不覆盖硬件接线、雷达协议文档或 RK3588 系统配置。

## AoT: 任务分解

| 序号 | 状态 | 任务 | 说明 |
|---|---|---|---|
| 1 | done | 项目结构扫描 | 确认核心文件和入口 |
| 2 | done | 静态可运行性检查 | `python -m py_compile main.py radar_iface.py UART_2.py UART.py` 通过 |
| 3 | done | 依赖与启动链路梳理 | 发现 `requirements.txt` 只声明 PySide6，底层还使用 pyserial/FastAPI/uvicorn |
| 4 | pending | 依赖补全 | 将运行所需依赖补入 `requirements.txt` |
| 5 | pending | 串口环境适配 | 确认 Windows 调试和 RK3588 `/dev/ttyS9` 部署分别如何配置 |
| 6 | pending | UI 与真实数据联调 | 验证 `main.py -> radar_iface.py -> UART_2.py -> serial` 数据链路 |
| 7 | pending | 清理冗余版本 | 判断 `UART.py` 是否为旧版，避免后续维护两个近似实现 |
| 8 | pending | 运行验收 | 在目标环境启动 UI、串口采集和 FastAPI，并检查错误提示 |

## 当前优先级

1. 补齐依赖：否则 `run.bat` 只能安装 PySide6，真实启动到 `UART_2.py` 时可能缺 `serial`、`fastapi` 或 `uvicorn`。
2. 明确串口策略：当前默认端口是 Linux/RK3588 的 `/dev/ttyS9`，Windows 下直接跑可能无法打开串口。
3. 联调真实数据：UI 已经通过 `radar_iface.get_vitals()` 拉取快照，下一步应验证真实雷达帧解析和 UI 展示是否一致。
4. 决定 `UART.py` 去留：`main.py` 实际依赖 `UART_2.py`，`UART.py` 可能是旧实现或备份。

## 验收标准

- 依赖安装后 `python main.py` 能启动 UI。
- 无硬件时 UI 能显示启动错误，不崩溃。
- 有硬件时心率、呼吸、在床、睡眠和体动数据能通过 UI 更新。
- FastAPI `:8000` 接口能返回处理后的雷达数据。
