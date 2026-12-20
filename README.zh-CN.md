# Product Shot · 商品图助手

从实拍照片制作透明底单品图，把商品整理成可离线打开的分类图库，一键导出完整页面长图。

[English](README.md) · [下载离线图库](https://github.com/zxh050527/product-shot-skill/raw/refs/heads/main/gallery.html) · [技能说明](SKILL.md) · [MIT 许可证](LICENSE)

![500 mL 冰红茶手机实拍与 AI 重绘透明商品图对比](iced-tea-comparison.png)

右侧棋盘格表示透明背景。AI 重绘可能改变包装小字，上架前请对照实物核对。

## 先试图库

下载 [gallery.html](gallery.html)，用桌面 Chrome 打开。无需安装软件包或登录 AI 账号。

![饮料、个护和家居三类原创插画的图库预览](preview.png)

1. 点击 **+ Images**，选择同类图片并填写分类。第一批图片会替换示例，继续添加可创建更多分类。支持 PNG、JPEG 和 WebP。
2. 点击 **Dark mode** 切换背景，检查透明边缘。选中分类后点击 **Export PNG**，即可导出包含屏幕下方内容的完整长图。
3. 关闭前点击 **Save HTML**。保存的网页包含所有分类和导入的图片，即使当前只显示一个分类。

图库在本地运行，无需联网。图片会连同原有元数据一起嵌入网页，分享前请检查隐私信息。大量高清图片可能占用较多内存，建议用适合展示的副本或分批处理。

## 安装 Codex 技能

```sh
git clone https://github.com/zxh050527/product-shot-skill.git "${CODEX_HOME:-$HOME/.codex}/skills/product-shot-skill"
```

开启新会话，上传实拍照片后可以这样说。

> 用 $product-shot-skill 把这批台灯做成透明 PNG。相同款式的多个角度合并参考，保留灯罩轮廓和金属拉丝质感。按颜色分类，每个分类导出一张长图。

技能负责指导 AI 识别款式、根据实拍修图并核对细节。重绘需要支持图片编辑的工具，参考图可能发送给对应的服务商。离线网页本身只整理和展示图片。上架前请对照实物核对文字、颜色与比例。

## 从表格批量生成

把商品清单另存为 UTF-8 编码的 products.csv，图片放在清单同级目录或子目录。按行排列展示顺序，规格列 spec 可省略。

```csv
file,name,category,spec
images/01.png,柑橘汽水,饮料,330 mL
images/02.webp,工作台灯,家居,姜黄色
```

在仓库目录运行以下命令，需 Python 3.9 及以上版本，无需第三方依赖。

```sh
python3 build.py products.csv collection.html
```

脚本会保留已有文件，重复生成时请使用新文件名。后续增删和调整顺序只需修改清单，再生成网页。反馈问题时请使用可公开的示例图片。
