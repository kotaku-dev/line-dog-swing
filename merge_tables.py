import re
p="README.md"; s=open(p,encoding="utf-8").read()
lines=s.split("\n")
start=next(i for i,l in enumerate(lines) if l.startswith("**各版用的模型与档位**"))
# 方法表最后一行
end=next(i for i,l in enumerate(lines) if l.startswith("| [009]"))
def img(num,path):
    return f'<a href="{path}"><img src="{path}still.png" width="200" alt="{num}"></a>'
rows=[
("000","submissions/000-baseline/","**DeepSeek-V4.1-Flash**（Max）","Pillow 矢量绘制 + 刚体旋转，24 帧 — 未通过（作者自评）：100×86 下糊成一团"),
("002","submissions/002-free-chatgpt-round2/","ChatGPT 免费版（默认）","第二轮：收到两条修正后重写（001 在目录）— 未通过（作者自评）：头变大 40% 吃掉身体，比 001 更差"),
("005","submissions/005-gemini-hydrogen-round3/","Gemini 4 Hydrogen（默认）","第三轮：拿到官方参考图后重做（003/004 在目录）— 未通过（判分人）：头身比、垂耳、毛边、表情、爪子都不是那只狗，摆起来像相机在歪"),
("007","submissions/007-claude-sonnet-free-round2/","Claude Sonnet 5.5（Extra）","第二轮：改成前后荡（006 在目录）— 未通过（判分人）：狗不对，秋千方向也不对"),
("008","submissions/008-doubao-seedance/","Seedance 2.0 Mini（免费档）","文生视频，收卷方抽帧、抠底、裁比例、转 GIF — **通过（判分人）**：狗是那只狗、方向也对"),
("009","submissions/009-mcode-code-drawing/","**MiniMax-M3.1-Flash**（Max）","纯代码手绘，透视缩放做前后荡 — 未通过（判分人）：生成通道被额度挡住；狗像小熊"),
]
new=["| # | 成品 | 模型（档位） | 方法与结果 |","|---|---|---|---|"]
for num,path,model,desc in rows:
    new.append(f"| [{num}]({path}) | {img(num,path)} | {model} | {desc} |")
new.append("")
new.append("002 / 005 / 007 是各模型的最终轮；前轮 001 / 003 / 004 / 006 与全部产物保留在 `submissions/`。")
lines[start:end+1]=new
open(p,"w",encoding="utf-8").write("\n".join(lines))
print("ok")
