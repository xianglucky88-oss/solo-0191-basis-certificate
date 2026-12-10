# Basis Certificate 算法规格

最大化 c·x，约束为 Ax=b 和 x≥0。系数可用整数、Fraction 或有理字符串，直接拒绝浮点输入。两阶段求解使用精确基线性系统和 Bland 选列规则，预算计量换基次数。最优、不可行及无界分别附带原对偶、分离向量或可行起点和改善射线。预算耗尽仅返回已用换基次数。

## 模块索引

| 模块 | 职责 |
| --- | --- |
| `basiscert/allowance.py` | Count basis changes across both solve phases and artificial cleanup. |
| `basiscert/basis.py` | Solve for current basic primal and dual values. |
| `basiscert/cleanup.py` | Pivot out zero artificial variables or drop redundant constraints. |
| `basiscert/columns.py` | Extract basis and entering columns without transposing the input. |
| `basiscert/delete_row.py` | Remove a certified redundant row from the working problem. |
| `basiscert/direction.py` | Compute how basic coordinates respond to a unit entering variable. |
| `basiscert/dual_row.py` | Identify an original row supporting a redundant canonical equation. |
| `basiscert/eliminate.py` | Solve a nonsingular square system by exact Gauss-Jordan elimination. |
| `basiscert/entering.py` | Pick the smallest index with strictly improving reduced cost. |
| `basiscert/expand.py` | Expand a vector supported on basic coordinates. |
| `basiscert/farkas.py` | Verify a strict separating hyperplane for an inconsistent system. |
| `basiscert/feasible.py` | Check a primal point against the original rows. |
| `basiscert/leaving.py` | Use the exact ratio test, breaking ties by basic column index. |
| `basiscert/lift_dual.py` | Restore normalized and removed constraint positions in a certificate. |
| `basiscert/model.py` | Standard form: maximize c·x subject to Ax=b and x≥0. |
| `basiscert/nonbasic.py` | Iterate allowed columns in Bland order. |
| `basiscert/normalized.py` | Flip negative right hand sides, recording the dual mapping. |
| `basiscert/objectives.py` | Build an alternate objective over an unchanged feasible region. |
| `basiscert/optimality.py` | Check weak-duality equality and both feasibility conditions. |
| `basiscert/phase_one.py` | Add one artificial variable per row with the feasible identity basis. |
| `basiscert/price.py` | Check the column inequalities of a dual vector. |
| `basiscert/rational.py` | Convert supported input scalars to exact rationals. |
| `basiscert/ray.py` | Construct a nonnegative null-space direction. |
| `basiscert/reduced.py` | Price an entering column against the current row multipliers. |
| `basiscert/replace.py` | Exchange one position of a basis. |
| `basiscert/restore.py` | Remove auxiliary columns and restore the caller's objective. |
| `basiscert/result.py` | A tagged solver result with the certificate appropriate to its status. |
| `basiscert/simplex.py` | Optimize from a feasible basis using Bland's pivot rule. |
| `basiscert/solve.py` | Run the two phases and emit a certificate in the original coordinates. |
| `basiscert/transpose.py` | Change orientation of a nonsingular square matrix. |
| `basiscert/unbounded.py` | Verify a feasible start and a ray with strictly improving objective. |
| `basiscert/vector.py` | Exact linear products. |
| `basiscert/verify.py` | Route results to independent certificate predicates. |

## 精确基热启动与参数证书

基快照锁定模型矩阵，按原始可行性和对偶可行性选择热启动分支。沿 RHS 和目标同时变化的方向给出最大稳定区间及二次价值。

原始价格可用不代表 RHS 可行。区间只认证当前基，允许其他基在端点取得同值。

| 已验证工作流 | 行为 |
| --- | --- |
| `python3 -m basiscert.demo dual_pivot` | RHS 变化后的精确对偶枢轴 |
| `python3 -m basiscert.demo warm_farkas` | 沿用热基产生精确 Farkas 证书 |
| `python3 -m basiscert.demo warm_objective` | 目标变化后保留原始可行热基 |
| `python3 -m basiscert.demo rational_stability` | RHS 和目标联合稳定区间 |

| 模块 | 职责 |
| --- | --- |
| `basiscert/basis_snapshot.py` | 保存约束矩阵身份、基和有效约束行 |
| `basiscert/reoptimize.py` | 按原始及对偶可行性修复基并映射证书 |
| `basiscert/dual_row.py` | 执行对偶枢轴的出基入基选择 |
| `basiscert/parametric.py` | 计算联合方向上的基稳定范围和目标多项式 |
