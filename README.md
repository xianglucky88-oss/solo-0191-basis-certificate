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

## 精确基热启动与参数证书

基快照锁定模型矩阵，按原始可行性和对偶可行性选择热启动分支。沿 RHS 和目标同时变化的方向给出最大稳定区间及二次价值。

原始价格可用不代表 RHS 可行。区间只认证当前基，允许其他基在端点取得同值。

| 已验证工作流 | 行为 |
| --- | --- |
| `python3 -m basiscert.demo dual_pivot` | RHS 变化后的精确对偶枢轴 |
| `python3 -m basiscert.demo warm_farkas` | 沿用热基产生精确 Farkas 证书 |
| `python3 -m basiscert.demo warm_objective` | 目标变化后保留原始可行热基 |
| `python3 -m basiscert.demo rational_stability` | RHS 和目标联合稳定区间 |
