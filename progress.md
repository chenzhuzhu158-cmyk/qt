# 进度记录

## 2026-06-03

- 使用规划流程梳理当前项目任务。
- 扫描项目目录：发现 `main.py`、`radar_iface.py`、`UART.py`、`UART_2.py`、`README.md`、`requirements.txt`、`run.bat`。
- 读取 README 与关键代码入口，确认项目是 Python 3.11 + PySide6 的床旁非接触生命体征监测界面原型。
- 检查类和函数边界，确认 `main.py` 通过 `radar_iface.py` 依赖 `UART_2.py`。
- 执行静态编译检查并通过。
- 记录依赖缺口、串口环境、旧版文件并存等后续风险。
- 用户确认使用 ELF 2 / ELF 2 Lite 板子，开始梳理 Windows 项目拷贝到板端 Linux 的部署方式。
- 已通过 SSH 连接板子 `192.168.137.133`，用户名 `elf`；远端主机名 `elf2-desktop`，系统为 aarch64 Linux，Python 版本为 3.10.12。
- 已在本机 `C:\Users\cyy\.ssh\config` 添加 `Host elf2`，并在板子上创建 `/home/elf/radar_qt` 目录。
- 已补齐 `requirements.txt`：新增 `pyserial`、`fastapi`、`uvicorn`。
- 已将当前项目文件同步到板子 `/home/elf/radar_qt`。
- 已在板子上执行 `python3 -m pip install --user -r requirements.txt`，依赖安装成功；`PySide6` 安装到 `/home/elf/.local`。
- 已在板子上执行语法编译和关键模块导入验证，结果通过。
- 排查 VSCode Remote-SSH 运行不显示 UI：SSH 环境缺少 `DISPLAY` / `WAYLAND_DISPLAY`，但板子桌面实际为 GNOME Wayland，`DISPLAY=:0`、`WAYLAND_DISPLAY=wayland-0`。
- 已新增并同步 `run_board.sh`，用于从 VSCode 远程终端启动 Qt 界面到板子本机屏幕。
- 已在板子上安装 `espeak`：`/usr/bin/espeak`，版本 `1.48.15+dfsg-3`。
- 已为 `main.py` 增加小屏自适应布局：屏幕宽度小于 1000 或高度小于 720 时进入 compact 模式，板端 Wayland 检测结果为 `compact=True`、窗口尺寸 `1024x600`。
- 根据用户反馈临时调整 compact 模式：保持启动全屏，取消滚动包装，实时页告警/建议/链路状态恢复到右侧；已同步到板子并启动新版进程。
- 根据用户反馈再次调整 compact 模式：左侧导航恢复桌面版宽度、文字和高度；实时页告警/建议/链路状态重新移动到下方；已同步到板子并启动新版进程。
- 使用重新确认的方案 A 重构实时监测首页：左侧导航保持原尺寸，顶部仅保留心率/呼吸/在床睡眠三张指标卡，中间双波形占主空间，底部改为单条告警/链路/帧计数状态栏；已同步到板子并启动新版进程。
- 已按同一监护仪式风格重构 compact 历史摘要页和设备调试页：历史页聚焦睡眠摘要、趋势、时间线和底部摘要栏；设备页聚焦雷达链路、串口、解析、API、运行日志和板端参数；已同步到板子并启动新版进程。
- 接入雷达模块后完成板端联调：程序进程运行，FastAPI `:8000` 正常，`/radar/raw` 连续采样帧计数从 404 增至 434，心率 78→81 bpm，呼吸 18→20 rpm，解析错误 0，CRC 错误 0。

## 2026-06-07

- 继续上次联调，发现旧板端 IP `192.168.137.133` 当前 SSH 超时，Windows 侧 `192.168.137.1` 网卡处于 Tentative 状态，暂时无法同步到板子。
- 已在本地 `radar_iface.py` 增加 UI 展示兜底：当心率或呼吸已有有效值但 raw 人体存在/在床仍为无人/离床时，Qt 展示层显示为有人、入床、清醒，避免比赛屏幕出现“有生命体征但显示无人”的冲突。
- 已用模拟快照验证兜底逻辑：raw `exist=0, bed=0, sleep_state=3` 且 `heart=81, breath=20` 时，UI 快照输出 `exist=1, bed=1, sleep_state=2, motion_state=1`。
- 已新增上位机 mock 测试模式：设置 `RADAR_MOCK=1` 时不导入真实串口模块，生成心率、呼吸、方位、睡眠、系统帧和最后一帧 HEX 等模拟数据。
- 已新增 `RADAR_COMPACT=1` 强制 compact 页面模式，便于在上位机预览板端布局。
- 已重构 compact 设备调试页，增加“串口解析字段总览”，展示人体、位置、心率、呼吸、睡眠统计、异常、系统帧、解析/CRC、最后一帧 HEX 等字段；上位机 UI 构造测试通过。
- 根据 1024x600 固定屏幕规则再次统一三页 compact 设计：左侧导航 142px、顶部 104px、底部 78px、中间内容吃满；设备页字段改为人体/生命体征/睡眠/系统四组，最后一帧 HEX 独立显示。已生成 `docs/screenshots/compact-*.png` 三页 mock 截图检查。
