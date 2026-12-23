# 数据中心监视平台值班交接 SOP / Data Center Monitoring Handover SOP

虚构教学样例，仅供桌面演练。
Fictional training sample for a tabletop exercise only.

## 1. 范围 / Scope

本演练仅涉及交班与接班人员共用的只读监视窗口。交接记录描述交班时刻的监视状态。

The exercise covers a read-only monitoring window shared by the outgoing and incoming operators. The handover record describes monitoring status at the shift change.

## 2. 状态证据 / Status evidence

交班记录包含总览状态、活动告警数和截图时间。截图时间取自窗口右上角的时钟。

The outgoing operator records the overview status, active alarm count and screenshot time. The clock in the upper right of the window supplies the screenshot time.

## 3. 窗口显示 / Window display

窗口恢复显示时，先载入上次缓存的总览。时钟独立运行。新数据到达后，总览随即更新。详情页单独显示最近一次采样时间。

When the window returns to view, it first displays the cached overview. The clock runs independently. The overview updates as new data arrives. A separate detail view shows the latest sample time.

## 4. 交接判定 / Handover decision

接班人员核对截图与交班记录。两者一致且总览显示“正常”、活动告警为零时，交接状态记为“已确认”。其余情况记为“待复核”。

The incoming operator compares the screenshot with the handover record. If they match and the overview shows “Normal” with zero active alarms, the handover is marked “Confirmed.” All other cases are marked “Pending review.”

## 5. 演练记录 / Exercise record

交班时窗口刚恢复显示。截图与记录均显示“正常”、活动告警为零。截图时钟与交班时刻一致。交接状态栏留空。

The window had just returned to view at shift change. Both the screenshot and the record show “Normal” with zero active alarms. The clock in the screenshot shows the handover time. The handover status field is blank.
