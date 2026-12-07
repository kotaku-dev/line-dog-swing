import re
p="README.md"; s=open(p,encoding="utf-8").read()

# 1) 统计句
old="**到目前为止 9 版提交，1 次通过。** 前 7 版全是写代码画"
new="**到目前为止 9 版提交，1 次通过。** 下表每个模型只列最终版，中间轮次（001 / 003 / 004 / 006）保留在 `submissions/` 里。前 7 版全是写代码画"
assert old in s; s=s.replace(old,new)

# 2) 档位表只留最终轮
s=s.replace("| 001 / 002 | ChatGPT 免费版（型号未显示） | 默认，界面无档位可选，实际未知 |",
            "| 002 | ChatGPT 免费版（型号未显示） | 默认，界面无档位可选，实际未知 |")
s=s.replace("| 003 / 004 / 005 | Gemini 4 Hydrogen（界面代号） | 默认，界面无档位可选，实际未知 |",
            "| 005 | Gemini 4 Hydrogen（界面代号） | 默认，界面无档位可选，实际未知 |")
s=s.replace("| 006 / 007 | Claude Sonnet 5.5（免费档） | **Extra**（客户端「Effort」档） |",
            "| 007 | Claude Sonnet 5.5（免费档） | **Extra**（客户端「Effort」档） |")
s=s.replace("| 009 | **MiniMax-M3.1-Flash**（MiniMax Code 网页版） | **Max**（界面可选最高档） |",
            "| 009 | **MiniMax-M3.1-Flash**（MiniMax Code 网页版） | **Max**（界面可选最高档） |\n\n002 / 005 / 007 是各模型的最终轮；前轮 001 / 003 / 004 / 006 与全部产物保留在 `submissions/`。",1)

# 3) 方法表只留最终版
keep={"000","002","005","007","008","009"}
lines=s.split("\n")
out=[]; dropped=[]
for l in lines:
    m=re.match(r"^\| \[(\d+)\]\(submissions/",l)
    if m and m.group(1) not in keep:
        dropped.append(m.group(1)); continue
    out.append(l)
s="\n".join(out)
print("dropped",dropped)

# 4) 方法列文字标明轮次
s=s.replace("| 同一模型，收到两条修正后重写 |","| 第二轮：收到两条修正后重写（001 在目录） |")
s=s.replace("| 同上，拿到官方参考图后重做 |","| 第三轮：拿到官方参考图后重做（003/004 在目录） |")
s=s.replace("| 同上（Sonnet 5.5 / Effort Extra），改成前后荡（缩放+上下位移） |","| 第二轮：改成前后荡，缩放+上下位移（006 在目录） |")

open(p,"w",encoding="utf-8").write(s)
