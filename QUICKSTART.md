# RPA 项目快速启动指南

## 方案 1: 使用 run.bat (推荐，Windows 环境)

1. 打开 File Explorer，进入：`D:\VScode codex工作区\rpa\downloader`
2. 双击 `run.bat` 运行（会自动创建虚拟环境、安装依赖、运行程序）

---

## 方案 2: 手动在 PowerShell / CMD 中运行

### 第1步：进入项目目录
```powershell
cd "D:\VScode codex工作区\rpa\downloader"
```

### 第2步：创建虚拟环境（首次运行）
```powershell
python -m venv .venv
```

### 第3步：激活虚拟环境
```powershell
.venv\Scripts\Activate.ps1
```
（如果在 CMD 中：`.venv\Scripts\activate.bat`）

### 第4步：升级 pip 并安装依赖
```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

### 第5步：安装 Playwright 浏览器驱动
```powershell
python -m playwright install
```

### 第6步：运行程序
```powershell
python main.py
```

---

## 方案 3: 使用 Windows 定时任务（部署自动化）

1. 打开 **任务计划程序** (Task Scheduler)
2. 右键 **任务计划库** → **创建基本任务**
3. 名称：`RPA Downloader Daily`
4. 触发器：选择 **每天** 或 **每周**，设置时间
5. 操作：**启动程序**
   - 程序/脚本：`C:\Windows\System32\cmd.exe`
   - 添加参数：`/c "D:\VScode codex工作区\rpa\downloader\run.bat"`
   - 开始于：`D:\VScode codex工作区\rpa\downloader`
6. 完成，并在任务属性中勾选 **使用最高权限运行**

---

## 配置说明

### 无需登录（推荐用于已授权内网）
编辑 `config.yaml`：
```yaml
need_login: false
login_url: ""
download_page_url: "http://your-internal-site.com/reports"
countries: ["China", "Japan"]
keywords: ["Sales", "Report"]
file_types: [".pdf", ".xlsx"]
```

### 需要登录
1. 编辑 `.env`（由 `.env.example` 复制）：
   ```
   RPA_USERNAME="your_username"
   RPA_PASSWORD="your_password"
   ```
2. 编辑 `config.yaml`：
   ```yaml
   need_login: true
   login_url: "http://your-site.com/login"
   download_page_url: "http://your-site.com/reports"
   ```

---

## 检查输出

运行后查看：
- **日志**：`logs/rpa.log`
- **下载的文件**：`downloads/2026-05/China/` 等
- **汇总报告**：`downloads/download_summary.xlsx`
