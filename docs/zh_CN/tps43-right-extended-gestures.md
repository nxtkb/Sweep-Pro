# TPS43 右手扩展手势

本页记录两个手动构建的右手独立测试版本。它们沿用 [TPS43 右手手势](tps43-right-gestures.md)
的接线和设备角色。不要刷到左手或把它们当作普通右手从机。默认构建矩阵和 `config/west.yml`
的默认驱动版本不变。

| 目标 | 私有驱动提交 | 功能 |
| --- | --- | --- |
| `sweep_right_tps43_extended` | `a765bc8bb674210d3cc5e7e8e2df78ff426809cf` | 蓝牙和 USB 双指捏合、双击智能缩放；保留原三指滑动、查词和 F19。 |
| `sweep_right_tps43_launchpad` | `c0572cb68a08a4f8a857b7419fc9f435f64c4d79` | 再加实验性三指开合、短暂掉指恢复和手势互斥。三指合拢抬手发 F18，张开只记日志；三指滑动也改为抬手提交。 |

驱动提交在私有仓库 `nxtkb/zmk-driver-azoteq-iqs5xx` 的
`codex/tps43-extended-gestures` 分支。需要对该仓库的读取权限。
缩放和 Safari 标签页概览需要另行启动 Sweep Pro 的 macOS 手势助手；F18 不需要桥接。
要用 F18 打开应用列表，在 macOS 里把它绑定到对应快捷键。

## 本地构建

在已从 `tps65` 运行 `west update` 的独立工作区根目录执行。以下命令会切换驱动的
检出版本，请勿在有未提交驱动改动或正在供其他项目构建的工作区执行。

```sh
repo=$(git rev-parse --show-toplevel)
driver=$(west list zmk-driver-azoteq-iqs5xx -f '{abspath}')
zmk=$(west list zmk -f '{abspath}')
cfg="$repo/config"
rev=a765bc8bb674210d3cc5e7e8e2df78ff426809cf
target=sweep_right_tps43_extended
overlays="$cfg/sweep_right_tps43_gestures.overlay;$cfg/sweep_right_tps43_extended.overlay"

# 仅在构建三指合拢测试版时取消下面三行的注释：
# rev=c0572cb68a08a4f8a857b7419fc9f435f64c4d79
# target=sweep_right_tps43_launchpad
# overlays="$overlays;$cfg/sweep_right_tps43_launchpad.overlay"

test -z "$(git -C "$driver" status --porcelain)" || exit 1
git -C "$driver" fetch https://github.com/nxtkb/zmk-driver-azoteq-iqs5xx.git \
    refs/heads/codex/tps43-extended-gestures &&
git -C "$driver" switch --detach "$rev" &&
west build -s "$zmk/app" -p always -d "build/$target" \
    -b nice_nano//zmk -S studio-rpc-usb-uart -S zmk-usb-logging -- \
    -DSHIELD=sweep_right -DZMK_EXTRA_MODULES="$repo" -DZMK_CONFIG="$cfg" \
    "-DEXTRA_CONF_FILE=$cfg/sweep_right_tps65_test.conf;$cfg/sweep_right_tps43_diag.conf;$cfg/sweep_right_tps43_extended.conf" \
    "-DEXTRA_DTC_OVERLAY_FILE=$overlays"
```

编译产物是 `build/$target/zephyr/zmk.uf2`。构建后可用 `west update zmk-driver-azoteq-iqs5xx`
恢复默认驱动。先用现有已知良好的固件验证硬件，再使用实验版本。
