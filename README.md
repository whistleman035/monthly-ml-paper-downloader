# RPA Downloader (Python + Playwright)

## 1) 安装
- 建议创建 venv:
  ```
  python -m venv .venv
  .venv\\Scripts\\activate
  ```
- 安装依赖:
  ```
  pip install -r requirements.txt
  ```
- 安装 Playwright 浏览器驱动:
  ```
  python -m playwright install
  ```

## 2) 配置

### 无需登录场景（推荐用于已授权内网访问）
- 编辑 `config.yaml`，设置 `need_login: false` 或 `login_url: ""` (空/null)
- 不需要配置 `.env` 凭据
- 只需配置 `download_page_url`、`countries`、`keywords`、`file_types` 等

### 需要登录场景
- 复制 `.env.example` -> `.env` 并填写 `RPA_USERNAME` 和 `RPA_PASSWORD`
- 或使用 Windows 凭据管理器 (keyring):
  ```
  python -m keyring set <service_name> <username>
  ```
  然后在 `.env` 中设置 `RPA_KEYRING_SERVICE=<service_name>`
- 编辑 `config.yaml` 填写 `login_url`、`download_page_url`、`countries`、`keywords`、`file_types` 等
- 设置 `need_login: true`（或留空默认）

## 3) 运行
- 手动运行:
  ```
  python main.py
  ```

## 4) Windows 定时任务部署
- 打开 任务计划程序 -> 创建基本任务
- 触发器: 选择每日/每周等
- 操作: 启动程序
  ```
  程序/脚本: C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe
  添加参数: -NoProfile -WindowStyle Hidden -Command "cd 'C:\\path\\to\\rpa\\downloader'; .venv\\Scripts\\python.exe main.py"
  ```
- 确保任务使用有权限的用户运行，并勾选"使用最高权限运行"

## 5) 输出说明
- 下载的文件按日期和国家自动归档到 `downloads/<YYYY-MM>/<Country>/`
- 汇总报告保存为 `downloads/download_summary.xlsx`
- 日志保存到 `logs/rpa.log`

## 6) 注意事项
- 此脚本模拟人工流程，不绕过 CAPTCHA 或权限控制
- 若目标站点有 CAPTCHA 需要手动处理或使用可授权的 API
- 凭据使用 .env 或 keyring 管理，不会被写入代码
