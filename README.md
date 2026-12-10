# Basis Certificate

为非负变量和等式约束的有理线性模型执行双阶段单纯形，输出可复算最优基、不可行或无界证书。

## Linux 运行

使用 Python **3.11.2**，仅依赖标准库。在仓库根目录执行以下命令。

```sh
python3 --version
python3 -m compileall -q basiscert
python3 -m basiscert.demo all
```

## Python 接口

```python
from basiscert import Model, solve, verify
model = Model(((2, 1),), (5,), (1, 0))
answer = solve(model)
assert answer.status == 'optimal' and verify(model, answer)
```

## 工作流

| 命令 | 验证内容 |
| --- | --- |
| `python3 -m basiscert.demo optimal` | 有理基与最优原对偶证书 |
| `python3 -m basiscert.demo infeasible` | 构造不可行分离向量 |
| `python3 -m basiscert.demo unbounded` | 返回保可行且增益严格为正的方向 |
| `python3 -m basiscert.demo degenerate` | 基退化、零步长与输入行翻转 |
| `python3 -m basiscert.demo costs` | 预算受限与相同可行域的目标换版 |
| `python3 -m basiscert.demo geometry` | 零变量、零行及独立顶点参考 |

输入约束及模块索引见 [PROJECT_SPEC.md](PROJECT_SPEC.md)。
