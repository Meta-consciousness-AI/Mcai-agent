# WPS 的 UAC 处置（2026-12-10）

> 现象：Windows 反复弹出「是否允许此应用对你的设备进行更改」，一段时间就再来一次。
> 记录目的：这类事会复发，把查到的事实、做过什么、怎么退回写在一处，下次不用重查。

## 一、查到的事实（管理员窗口只读诊断，2026-12-10 20:47）

| 项 | 结果 |
|---|---|
| 服务 `wpscloudsvr` | 已停止、启动类型**手动**、以 `LocalSystem` 运行；指向 `C:\Program Files (x86)\Kingsoft\office6\wpscloudsvr.exe` |
| WPS 实际安装位置 | `C:\WPS Office\12.1.0.24657\`（从计划任务动作里看到）；`Kingsoft\office6` 是旧目录 |
| 计划任务 | 只有一条：`WpsUpdateTask_HP`，时间触发，运行级别 **Limited（本身不要求管理员）**，动作 `C:\WPS Office\12.1.0.24657\wtoolex\wpsupdate.exe -from=task -source=task` |
| 启动项 | 注册表 Run 与启动文件夹里**没有 WPS** |
| 近七天事件 | 应用日志里没有 WPS 相关错误或更新记录 |

## 二、判断

- **弹 UAC 最可能是 WPS 自动更新**：任务以普通权限跑，但 `wpsupdate.exe` 装包时会自己申请管理员权限，于是弹窗；按时间表周期性跑，所以"反复"。
- **这个判断是推断，不是结论**——验证方式是停掉更新任务后观察一到两天。
- **旧结论已作废（2026-12-10 撤回）**：此前把 `wpscloudsvr` 记为「UAC 反复弹窗的根因」。以系统账户运行的服务**不会**弹 UAC（UAC 只在有程序申请提权时出现），它最多是被弹窗处理过的结果。另外它指向的旧目录里可能连可执行文件都没有。

## 三、已做（可逆）

2026-12-10 20:5x，作者在管理员窗口执行：

```powershell
Disable-ScheduledTask -TaskName "WpsUpdateTask_HP"
```

返回 `State = Disabled`。

**回滚（一行）**：

```powershell
Enable-ScheduledTask -TaskName "WpsUpdateTask_HP"
```

## 四、观察窗与判据

- 观察**两天**（至 2026-12-12）：期间还弹不弹。
- **不再弹** → 判断成立，保持现状，并把结论写回本文件。
- **仍然弹** → 判断不成立。必须记录弹窗上的**程序名与发布者**（截图即可），再按那个名字去找。

## 五、已知代价与未决

- 停用更新任务 ＝ **不再自动升级**，WPS 的安全补丁也不会自动跟。要长期如此，应在 WPS 设置里一并关掉自动更新，或改用其他办公软件——属使用决定，由作者定。
- **服务 `wpscloudsvr` 未动**：它现在是"已停止 + 手动"，且指向旧目录，不构成弹窗来源。此前设过"禁用"，后来被改回"手动"（推测是某次 WPS 更新重新注册）。若停用更新任务后它又被改回，说明另有 WPS 组件在动它，届时再查。
- 待核（可选，一行）：`Test-Path "C:\Program Files (x86)\Kingsoft\office6\wpscloudsvr.exe"`——若为 False，那个服务是孤儿，可以直接忽略。

## 六、2026-12-16：弹窗原文到手，判断要改

**作者截图里的原文：** 用户帐户控制 →「WPS服务程序，提供账号登录、云存储等服务」→ 已验证的发布者 **Zhuhai Kingsoft Office Software Co., Ltd.** → 文件源：此计算机上的硬盘驱动器。

**据此查到：**

| 项 | 结果 |
|---|---|
| 弹窗那个程序是谁 | `C:\WPS Office\12.1.0.24657\office6\wpscloudsvr.exe`（版本 12,1,0,24657，文件描述 "WPS Office service program for service such as login and Cloud storage"，**与弹窗文字对得上**） |
| 系统里注册的服务 | 仍指向 **旧目录** `C:\Program Files (x86)\Kingsoft\office6\wpscloudsvr.exe`——**该文件已不存在**（旧目录 0 项）；服务状态 Stopped、启动类型 Manual |
| 停用任务之后有没有再动过 | **有**：`C:\WPS Office\12.1.0.24657\utility\install.ini` 于 **12-15 16:30** 被改，安装目录 12-15 16:56 更新过 |

**修正上一版判断：**

1. **弹窗程序已确认＝`wpscloudsvr.exe`（WPS 云服务程序）**，不再是"待查"。
2. **它弹窗的原因**：WPS 要安装或修复云服务（要写服务注册、以管理员身份启动），这需要提权 → 弹 UAC。而现有服务注册指向**已不存在**的旧路径，属于坏注册，WPS 每次检查到都可能尝试重修——这能解释"反复"。
3. **原「自动更新器」假说：已部分失效**——`WpsUpdateTask_HP` 已停用，但 12-15 仍有 `install.ini` 变动。要么那条任务被恢复/重建，要么 WPS 启动时自己会检查更新。**任务当前状态未核实**（沙箱列不出来，需作者窗口一行）。
4. **旧结论「`wpscloudsvr` 是根因」的修正版**：以系统账户运行的服务不弹 UAC 这句仍然对；但**这个服务的安装/修复程序（`wpscloudsvr.exe`）会请求提权**——它才是弹窗主体。

**下一步（一步一确认，都需管理员）：**

1. 先核任务是否被恢复：`Get-ScheduledTask -TaskName "WpsUpdateTask_HP" | Select-Object TaskName,State`
2. 关键事实还缺一个：**弹窗在什么时点出现**——开机后？打开 WPS 时？平时随机？这决定触发源。
3. 若确认是 WPS 自己反复重修那个坏服务，可选处置（待作者定）：
   - 在 WPS 设置里关闭云服务/账号登录；
   - 把坏的服务注册改指到现有路径（`sc.exe config wpscloudsvr binPath= ...`）或删掉它（`sc.exe delete wpscloudsvr`）；
   - 或者一次性点「是」让它修好，之后不再弹（代价：云服务常驻、以系统账户运行）。

## 七、2026-12-16 下午：停用被恢复了

作者管理员窗口查询（12-16）：

- `Get-ScheduledTask -TaskName "WpsUpdateTask_HP"` → **State = Ready**（12-10 曾为 Disabled）。**停用被恢复了**。至于什么恢复了它——它与 12-15 的目录变动在时间上接近（`install.ini` 12-15 16:30 被改、安装目录 16:56 更新），但**那只是时间上的接近，不是证据**；也可能是一次 WPS 启动、或某个自修复动作。**"被更新装回来"是推断，未证实。**
- 按「动作」筛全部计划任务，匹配到的仍只有 `WpsUpdateTask_HP` 一条（Action = `C:\WPS Office\12.1.0.24657\wtoolex\wpsupdate.exe -from=task -source=task`）。

**文件描述核对（`0001` 沙箱只读，12-16）：**

| 程序 | 文件描述 |
|---|---|
| `...\wtoolex\wpsupdate.exe` | WPS Office Expansion tool |
| `...\office6\wpscloudsvr.exe` | WPS Office service program for service such as login and Cloud storage |

**弹窗里那句「WPS服务程序，提供账号登录、云存储等服务」与后一行对得上**，与更新程序对不上 → 弹窗主体仍是 `wpscloudsvr.exe`。

**推断（还没验证）**：链路是「计划任务 → 更新程序 → 安装或修复云服务 → `wpscloudsvr.exe` 请求提权 → UAC」。这能解释"平时冒出来"（按时间表周期性触发）。

**下一步**：

1. 再停用任务：`Disable-ScheduledTask -TaskName "WpsUpdateTask_HP"`（并在 WPS 设置里把**自动更新关掉**，否则可能再被装回来）；
2. 查节奏：`Get-ScheduledTaskInfo -TaskName "WpsUpdateTask_HP"` 看 `LastRunTime` / `NextRunTime`；`(Get-ScheduledTask -TaskName "WpsUpdateTask_HP").Triggers` 看触发方式；
3. 下次弹窗点「显示更多详细信息」截图——那一步能看到程序路径，可确认是否 `wpscloudsvr.exe` 以及它是否带参数（如 `/install`）。

**服务注册（指向已不存在的旧路径）仍不动**——先确认触发源再决定修它还是删它。

## 八、2026-12-16 10:5x：节奏出来了

作者管理员窗口的输出：

| 项 | 值 |
|---|---|
| `LastRunTime` | **2026-12-16 10:44:44** |
| `NextRunTime` | **2026-12-16 11:44:44** |
| `LastTaskResult` | 0 |

**→ 这条任务每小时跑一次（每小时的第 44 分）。**

**关键旁证**：作者 10:46 那张 UAC 截图，紧跟在 10:44:44 这次运行之后——**时间上吻合**。

**更正要收窄**：上一版写"停用被恢复是 12-15 的更新干的"——**那只是推断，未证实**（见第七节）。能说的只有两句：① 任务现在每小时 :44 跑一次；② 10:44 那次运行后两分钟出现了弹窗。时间上吻合≠因果已证，**要等停用后的 11:44、12:44 是否还弹**。

**已做**：2026-12-16 10:5x 再次 `Disable-ScheduledTask -TaskName "WpsUpdateTask_HP"`，返回 `State = Disabled`。

**观察判据**：看 **11:44** 与 **12:44** 两个时点还弹不弹。

- 不弹 → 链路成立，保持现状（并把 WPS 设置里的自动更新关掉，防止再次被装回）；
- 还弹 → 说明另有触发者，下次弹窗点「显示更多详细信息」截图。

## 九、2026-12-16 11:0x：WPS 设置里没有"自动更新"这一项

作者翻完设置中心（截图）：界面／工作环境／组件管理／消息提醒／其他（切换窗口管理模式、安装目录完整性检测、恢复初始默认设置）——**没有"自动更新"开关**。

所以原先「把 WPS 设置里的自动更新关掉」这条建议**作废**（这个版本没有这个选项）。能做的只剩一件：**让任务保持 Disabled**；以后若它又变 Ready，说明被恢复了，再查是什么恢复的。

另外：作者已把「沙箱保护」「SSL 安全校验」两个开关打开（截图从灰变蓝）。

**新线索（值得记）**：设置里有「安装目录完整性检测」——WPS 会检测安装目录的改动。所以**不要去改安装目录里的文件**（改名/删除 exe 这类做法会被它检出并修复），要动只动系统里的服务注册或任务。

## 变更记录

- 2026-12-10：建立。同日撤回「`wpscloudsvr` 是 UAC 根因」的旧结论；停用 `WpsUpdateTask_HP` 作为可逆的第一步，观察两天。
- 2026-12-16：弹窗原文到手（WPS服务程序／Zhuhai Kingsoft）；确认为 `C:\WPS Office\...\office6\wpscloudsvr.exe`；发现服务注册指向已不存在的旧路径、且 12-15 仍有更新动作——上一版"自动更新器"假说部分失效，判断改见上。
- 2026-12-16 下午：查到 `WpsUpdateTask_HP` 已从 Disabled 变回 **Ready**（与 12-15 那次更新吻合）；核对文件描述确认弹窗主体＝`wpscloudsvr.exe`；链路推断为"任务→更新程序→修云服务→UAC"，待「显示更多详细信息」截图确认。
- 2026-12-16 10:5x：查出任务**每小时 :44 跑一次**（LastRun 10:44:44 / NextRun 11:44:44），与 10:46 的 UAC 截图时间吻合；再次停用（Disabled），看 11:44、12:44 还弹不弹。
