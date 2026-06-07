# 当前发现

## 项目结构

- `main.py`：PySide6 主界面，包含实时监测、历史摘要、设备调试等页面。
- `radar_iface.py`：UI 与底层 UART 的接口层，`main.py` 只通过这里读取快照和启动雷达。
- `UART_2.py`：当前实际使用的底层串口、协议解析、数据缓存和 FastAPI 服务实现。
- `UART.py`：与 `UART_2.py` 高度相似，但 `main.py` 不直接依赖，疑似旧版或备份。
- `requirements.txt`：目前只有 `PySide6>=6.7,<7`。
- `run.bat`：安装依赖后运行 `python main.py`。

## 静态检查

- 已执行：`python -m py_compile main.py radar_iface.py UART_2.py UART.py`
- 结果：通过，说明当前文件语法层面没有阻断。

## 风险和待确认点

- `requirements.txt` 缺少底层导入需要的依赖：`pyserial`、`fastapi`、`uvicorn`。
- `UART_2.py` 默认串口为 `/dev/ttyS9`，适合 RK3588/Linux，Windows 本机调试需要确认端口或加配置入口。
- `UART_2.py` 会启动 FastAPI 服务监听 `0.0.0.0:8000`，需要确认端口占用和目标环境网络策略。
- `UART.py` 与 `UART_2.py` 并存，后续修改协议解析时容易出现维护分叉。
- 当前未实际运行 `python main.py`，因为这会尝试打开真实串口设备。
