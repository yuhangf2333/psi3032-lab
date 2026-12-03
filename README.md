# docweb · PSI3032 实验教程站

左边是讲义 PDF 的 1:1 网页版（逐页还原，可直接在空白处、表格和方框里填写），右边是整台接线的三维模型；模型下方显示当前题号（如 3.1.2）和要设置的仪器参数（葡语，只写怎么接、怎么设，不写标题和计算）。
用 [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) 生成，模型用 Google [`<model-viewer>`](https://github.com/google/model-viewer) 显示（已放在 `docs/assets/vendor/`，离线可用）。

## 预览

双击 `启动预览.cmd`，或在本文件夹里：

```powershell
python -m mkdocs serve -a 127.0.0.1:8032
```

打开 <http://127.0.0.1:8032/>。直接双击 `site/` 里的 html 时浏览器不允许读取模型，只会显示静态图。
生成静态网站：`python -m mkdocs build`（输出到 `site/`）。依赖版本见 `requirements.txt`（MkDocs 2.0 与 Material 不兼容，锁在 1.x）。

## 讲义页是从 PDF 生成的

`docs/exp5-mosfet.md`、`docs/exp6-cmos.md`、`docs/exp7-555.md` 都由 `tools/pdf2page.py` 从 `sources/` 里的讲义 PDF 生成，不要手改。PDF 有新版本时替换 `sources/` 里的文件，再重新生成：

```powershell
python -I tools\pdf2page.py sources\exp5.pdf docs\exp5-mosfet.md --assets docs\assets\roteiro\exp5 --title "Exp. 5 · Amplificador MOSFET"
python -I tools\pdf2page.py sources\exp6.pdf docs\exp6-cmos.md --assets docs\assets\roteiro\exp6 --title "Exp. 6 · Circuitos CMOS"
python -I tools\pdf2page.py sources\exp7.pdf docs\exp7-555.md --assets docs\assets\roteiro\exp7 --title "Exp. 7 · Multivibradores"
```

- 文字、色条、表格线、方框、页脚都按 PDF 坐标放在 A4 页面上，字体字号相同；嵌入的图片和矢量线稿（电路图）从 PDF 按 4 倍分辨率截出。
- 自动放透明输入框的地方：空表格单元（含合并单元格）、单元格里 “V_t =” 后面或 “I_D = ___ mA” 中间、方框、封面 “NOTA:” 右侧、页面上的大片空白。填的内容只存在本机浏览器。
- 打印（Ctrl+P）时只输出讲义页，每页一张 A4，带上已填写的内容。

## 题号、设置与滚动锚点

- 每个实验的数据文件（`docs/javascripts/exp5-wiring.js`、`exp6-wiring.js`、`exp7-555.js`）里有 `steps`：每一步是讲义的一题，含题号 `tag`、要显示的接线模型 `scene`、仪器设置 `settings`，以及可选的分项 `variants`（表格的各行、各个读数，模型下方出现切换按钮）。
- 讲义里哪一行切换到哪一步，写在 `tools/pdf2page.py` 的 `LAB_PAGES`：`("text", 行首文字, 步骤[, 分项])` 按阅读顺序找下一行，`("row", 页, y, 步骤[, 分项])` 指定表格的某一行。改完重新生成讲义页即可。
- 实验 5、6 的 `steps` 写在 `front-panel-models/design/exp5_connections.py`、`exp6_connections.py` 末尾，由 `exp56_assembly.py` 写进数据文件；实验 7 直接改 `exp7-555.js`。

## 三维模型

实验台三个实验共用同一布局（`front-panel-models/design/exp56_instruments.py`）。上层置物架从左到右是 E3631A 电源、33500B 发生器叠在 34401A 台式万用表上、MSOX2002A 示波器。下层工作台放实验板。实验 5 只在测导电参数 kn 和串联直测 ID 时摆出 TY720 手持表，表放在板子右侧。实验 6 的电阻箱 2786 横放在主桌上、实验板左后方，电容箱 1412-BC 用四个橡胶垫支在电阻箱上，避开提手。TY720 放在板子左侧。
实验 5 的万用表用微型测试钩扣住板上的金属焊片。测量栅极时，G3 焊片与 C1 的栅极端、RG1 和 RG2 相连。交流测量时，CH1 和 CH2 的地钩分别接左右 GND 焊片。
实验 6 的 CMOS 板摆在主桌右半边，左侧留给箱体和万用表走线。板子按照片转了 90°，8–14 号插孔在靠操作者的前排（8 在左、14 在右），7–1 号在后排。
实验 6 的反相器（3.1、3.2）以 P7 为公共地。电源 COM 接 P7，跳线 P7–P10 和 P10–P6 将两个未用栅极接地，发生器地线接 P6。静态测量时 R1 接在 P4 和 P7 之间，动态测量时用短线连接 P4 和 P7。

```powershell
# 实验 5、6：生成全部工况、检查网表与导线几何，再渲染海报图
cd ..\front-panel-models\design
python exp56_assembly.py 5 6
python test_exp56_reference.py --export --contacts
D:\software\blender\blender.exe -b --factory-startup --python-exit-code 1 --python exp56_blender.py -- --experiment 5 6
# 实验 7：生成三个工况，复制到 docs/assets/models/，再渲染海报图
cd ..\..\lab555\design
python assemble_bench.py
D:\software\blender\blender.exe -b --factory-startup --python-exit-code 1 --python ..\..\front-panel-models\design\exp7_posters.py
```

实验 7 生成在 `lab555/assets/`，需要把 `bench-*.gltf`、`bench-*.bin` 复制到 `docs/assets/models/`。

## 文件

```
mkdocs.yml                 站点配置、导航
overrides/lab.html         实验页模板：左讲义 + 右模型与题号设置
tools/pdf2page.py          PDF → 网页讲义（含滚动锚点 LAB_PAGES）
sources/exp5|6|7.pdf       讲义原件
docs/exp5-mosfet.md        实验 5（生成）
docs/exp6-cmos.md          实验 6（生成）
docs/exp7-555.md           实验 7（生成）
docs/assets/roteiro/expN/  各实验的插图（生成）
docs/javascripts/
  exp5-wiring.js           实验 5 的工况、步骤、相机（生成）
  exp6-wiring.js           实验 6 的工况、步骤、相机（生成）
  exp7-555.js              实验 7 的工况、步骤、相机
  lab-stage.js             右侧：随滚动换模型、显示题号与设置、分项按钮、俯视按钮
  lab-doc.js               填写框保存；文字宽度对齐 PDF
docs/stylesheets/lab.css   页面与布局
docs/assets/models/        整台接线模型（.gltf / .bin）及 .webp 海报图；实验 5、6 在 exp56/
```

## 加新实验

1. 讲义 PDF 放进 `sources/`，用上面的命令生成 `docs/<实验>.md`（右侧先留空）；
2. 在 `mkdocs.yml` 的 `nav` 里加一行，首页 `docs/index.md` 加一张卡片；
3. 有了模型以后：仿照 `exp7-555.js` 写数据文件（`scenes`、`steps`、`cameras`），在 `tools/pdf2page.py` 的 `LAB_PAGES` 里加上这份讲义的锚点，再重新生成讲义页。
