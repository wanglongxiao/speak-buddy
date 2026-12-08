# SpeakBuddy

[English](README.md) | [简体中文](README.zh-CN.md)

SpeakBuddy 是一款面向中学生的 AI 英语口语练习应用。通过简短的日常对话、朗读练习、鼓励式反馈和稳定的美式英语伙伴音色，帮助孩子更愿意开口，建立信心并提升流利度。

应用优先适配手机，提供轻松、友好的练习体验。Buddy 会先肯定学生做得好的地方，每次给出一个重点改进建议，示范更自然的表达，并介绍实用的新词。

## SpeakBuddy 如何帮助学习

### 面向学生

- **轻松开口：** 围绕学校、友谊、旅行、兴趣、家庭和日常生活展开对话。
- **先鼓励再纠正：** 每次回答都先得到具体、积极的反馈。
- **重点辅导：** 每次聚焦一个小改进，避免频繁打断对话。
- **朗读训练：** 通过每日句子练习节奏、清晰度、发音和表达长度。
- **自适应难度：** Easy、Normal、Hard 和 Expert 四档调整词汇、问题深度和句子复杂度。
- **每日新内容：** AI 定期生成话题与朗读材料，按学习者配置分配内容。
- **可见的进步：** 经验值、连续练习天数、说话时长、评分和徽章帮助形成学习习惯。

### 面向家长

- 查看每日、每周和每月的口语练习情况。
- 跟踪流利度、表达长度、用词准确度、发音和相关性。
- 阅读鼓励式学习总结。
- 通过图表和练习历史观察进步。
- 使用带签名的分享链接和二维码打开家长视图。
- 每个孩子的账户、话题、练习记录、评分、经验值和徽章独立保存。

## 主要页面与功能

| 页面 | 功能 |
| --- | --- |
| **首页**（`/`） | 展示今日练习、经验值、连续练习天数和说话时长；开始任务时随机选择当天尚未完成的话题。 |
| **朗读**（`/warmup`） | 从随机每日句子开始，循环练习整套材料，并分组评价。 |
| **话题**（`/topics`） | 展示 AI 生成的对话话题，支持通过语音创建自定义话题。 |
| **话题练习**（`/practice`） | 直接进入所选话题，流式播放首个问题并识别口语回答；每个完成的话题获得五维评价。 |
| **进步看板**（`/progress`） | 展示日、周、月总结、评分趋势、练习活动和鼓励式总体评价。 |
| **家长视图**（`/progress/parent`） | 提供带签名的学习摘要和分享二维码，适合打印。 |
| **历史**（`/history`） | 查看当前学习者的历史问题、转写结果和辅导反馈。 |
| **徽章**（`/trophy`） | 展示已获得和待解锁的徽章。 |
| **账户与设置**（`/account`、`/settings`） | 管理账户、语言、难度、语速、昵称和 Buddy 音色。 |

## BytePlus 服务

SpeakBuddy 的 AI 与云端工作流集成以下 BytePlus 服务：

| 服务 | 用途 |
| --- | --- |
| **ModelArk / DeepSeek V4.1 Flash** | 生成每日话题和朗读内容、创建自定义话题，并提供结构化口语辅导。 |
| **Seed Speech ASR** | 将练习语音转写为英语文本；支持流式识别和上传录音识别。 |
| **Seed Speech TTS** | 按所选语速流式播放提示和回复，支持六种英语音色。 |
| **TOS 对象存储** | 保存上传录音和生成的语音，可配置七天生命周期自动清理。 |
| **veFaaS** | 使用一个预留实例、最多一个实例和一个 Uvicorn worker 运行 FastAPI 应用。 |
| **BytePlus API Gateway** | 将 HTTPS 浏览器请求和 WebSocket 连接路由到已部署的 veFaaS 函数。 |

API key、AK/SK、会话密钥和模型 endpoint ID 均通过服务端环境变量注入，不写入前端代码或提交到仓库。

## 口语练习流程

1. 开始今日任务时随机选择未完成的话题，也可自行选择或创建话题。
2. 打开话题后，Buddy 流式播放首个问题。
3. 完整播放问题后，浏览器开始识别学生回答；麦克风按钮可中断播放。
4. Seed Speech ASR 转写实时语音，也支持上传录音作为浏览器兼容方案。
5. ModelArk 返回鼓励、重点改进建议、示范表达、新词和评分。
6. Seed Speech TTS 朗读 Buddy 的回复。
7. 完成话题后保存评价，更新进度、经验值、连续练习天数和徽章。

朗读模式使用独立流程，每十句组成一组进行评价。

## 技术栈

- 本地 Python 3.11，生产依赖兼容 Python 3.9
- FastAPI、Uvicorn、Pydantic v2、SQLModel、SQLite
- Jinja2、HTMX、Alpine.js、Tailwind CDN、Chart.js、Lucide 图标
- BytePlus ModelArk、Seed Speech ASR/TTS、TOS、veFaaS、API Gateway
- 开发环境支持确定性的本地 AI 和音频回退

## 本地运行

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

打开 [http://localhost:8000](http://localhost:8000)。麦克风采集需要 localhost 或 HTTPS。

也可以使用 `uv`：

```bash
uv venv --python 3.11
source .venv/bin/activate
uv pip install -r requirements.txt
uv run uvicorn app.main:app --reload --port 8000
```

## 配置

设置 `MOCK_AI=true` 可运行完全本地的示例。设置 `MOCK_AI=false` 时，需要配置：

- `SESSION_SECRET`：用于签署账户和家长分享令牌的长随机值。
- `MODELARK_API_KEY`、`MODELARK_BASE_URL`、`MAIN_AGENT_ENDPOINT`。
- `SPEECH_API_KEY`、Seed Speech ASR/TTS 地址及资源 ID。
- `BYTEPLUS_TTS_VOICE`：必须为支持的英语音色，默认 Candice（`en_female_candice_emo_v2_mars_bigtts`）。
- `STORAGE_BACKEND=tos`、BytePlus AK/SK、区域、endpoint 和私有 TOS 桶。签名 URL 只在服务端使用，浏览器通过带会话校验的 `/api/audio/...` 读取音频。
- `APP_BASE_URL`：部署时设置为外部可访问的 HTTPS 应用地址。

生产配置不能使用默认会话密钥，也不能使用不支持的 Buddy 音色。流式播放失败时会使用相同音色重试完整音频；中断播放不会切换为浏览器系统语音。可在 BytePlus 控制台配置 TOS 桶的七天生命周期。

## 账户与数据

匿名访客通过签名的 HttpOnly Cookie 获得独立访客账户。随机身份标识可避免实例重建后旧 Cookie 匹配到其他用户。`/account` 支持创建和切换有密码保护的学习者账户。练习历史、内容、评分、经验值、徽章和进度均按用户隔离。每个练习窗口拥有独立对话 ID，结束一个窗口不会结束另一个窗口的对话。

应用使用实例内 SQLite，适合单预留实例运行。多实例扩容或滚动发布时，如需严格保持状态一致，应使用外部共享数据库。

2026 年 11 月的云端部署已下线。历史启动命令、环境变量、验证结果和状态限制可参阅[部署记录](DEPLOYMENT_20261108.md)。

## 测试与质量检查

```bash
pytest
ruff check app
black --check app tests
node --test tests/audio-regression.cjs
```

测试覆盖页面路由、账户隔离、每日内容发布、分组评分、ASR、TTS、AI 辅导、话题、难度、游戏化、说话时长、发音和 TOS 回退。音频回归检查覆盖首次播放、多轮对话、中断、相同音色重试和麦克风复用。

## 项目结构

- `app/routers/`：页面和 API 路由。
- `app/services/`：内容、评价、认证和进度工作流。
- `app/skills/`：AI、语音、存储、评分和游戏化能力。
- `app/templates/`、`app/static/`：服务端渲染的移动优先界面。
- `plans/`：运行时使用的可编辑提示词和产品设计。
