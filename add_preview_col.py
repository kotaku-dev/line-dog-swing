import re
p="README.md"
s=open(p,encoding="utf-8").read()
lines=s.split("\n")
i=next(k for k,l in enumerate(lines) if l.startswith("| # | 方法 | 结论 | 备注 |"))
j=i+2
while j<len(lines) and lines[j].startswith("| ["):
    j+=1
new=["| # | 成品 | 方法 | 结论 | 备注 |","|---|---|---|---|---|"]
for l in lines[i+2:j]:
    m=re.match(r"^\| \[(\d+)\]\((submissions/[^)]+)\) \| (.*)$", l)
    assert m, l
    num,path,rest=m.group(1),m.group(2),m.group(3)
    cell=f'<a href="{path}/"><img src="{path}/preview100.png" width="100" alt="{num}"></a>'
    new.append(f"| [{num}]({path}/) | {cell} | {rest}")
lines[i:j]=new
open(p,"w",encoding="utf-8").write("\n".join(lines))
print("rows",len(new)-2)
